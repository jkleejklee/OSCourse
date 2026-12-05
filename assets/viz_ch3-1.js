/* ============================================================
   内存管理基础 · 地址转换交互演示（原生 JS，无依赖）
   分页 / 分段 / 段页式；分页含 TLB 命中与未命中流程
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel.pg-viz');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };

  var PAGE_TBL = [5, 2, 7, 0, 3, 6, 1, 4];
  var TLB0 = [[1, 2], [3, 0], [5, 6]];
  var SEGS = [{ base: 0, len: 800 }, { base: 1024, len: 1500 }, { base: 3072, len: 600 }, { base: 4096, len: 2048 }];
  var SEGPAGES = [[5, 2, 7], [1, 6, 3], [4, 0, 2], [2, 7, 1]];
  var MODES = {
    paging: {
      name: '分页地址转换',
      nodes: ['分解地址', '查快表 TLB', '查页表', '拼接物理地址', '访问内存'],
      defaults: [2, 356],
      labels: ['页号 p（0~7）', '页内偏移 d（0~1023）'],
      note: '页大小 = 1 KB = 1024 B，偏移占 10 位。页表：页 0→框 5，1→2，2→7，3→0，4→3，5→6，6→1，7→4。TLB 初始缓存页 1、3、5；输入其它页号可观察未命中后的查表与回填过程。'
    },
    segment: {
      name: '分段地址转换',
      nodes: ['分解地址', '查段表', '越界检查', '拼接物理地址', '访问内存'],
      defaults: [1, 256],
      labels: ['段号 s（0~3）', '段内偏移 d（0~1023）'],
      note: '段表：段 0 基址 0、段长 800；段 1 基址 1024、段长 1500；段 2 基址 3072、段长 600；段 3 基址 4096、段长 2048。把段号设为 0、偏移设为 900，可观察段长越界中断。'
    },
    segpage: {
      name: '段页式地址转换',
      nodes: ['分解地址', '查段表', '段长检查', '查页表', '拼接物理地址', '访问内存'],
      defaults: [1, 1, 256],
      labels: ['段号 s（0~3）', '段内页号 p（0~3）', '页内偏移 d（0~1023）'],
      note: '段页式：每段有自己的页表，每页 1 KB。段 1 的页表为 [1, 6, 3]，即段内页 0→框 1、1→框 6、2→框 3。段内页号超出该段页表长度会触发越界中断。'
    }
  };

  var el = {
    inputs: $('pgInputs'), note: $('pgNote'), modeName: $('pgModeName'), logic: $('pgLogic'),
    flow: $('pgFlow'), addr: $('pgAddrFlow'), tableName: $('pgTableName'), table: $('pgTable'),
    tlb: $('pgTlb'), mem: $('pgMem'), paBox: $('pgPaBox'), phys: $('pgPhys'), expr: $('pgExpr'),
    desc: $('pgDesc'), checks: $('pgCheckBody'),
    cur: $('pgCur'), total: $('pgTotal'),
    reset: $('pgReset'), prev: $('pgPrev'), play: $('pgPlay'), next: $('pgNext')
  };

  var mode = 'paging', vals = MODES.paging.defaults.slice(), steps = [], idx = 0, timer = null, speed = 1;

  function pad(n, w) { var s = String(n); while (s.length < w) s = '0' + s; return s; }
  function cloneTlb(t) { return t.map(function (x) { return x.slice(); }); }
  function framePage(f) { var p = PAGE_TBL.indexOf(f); return p < 0 ? '空闲' : '页 ' + p; }

  function simulate(m, v) {
    var out = [];
    function add(o) {
      out.push(Object.assign({
        mode: m, active: 0, done: [], parts: [], bits: '', desc: '',
        tlb: [], tlbHit: null, tlbHitIdx: -1, tlbFresh: -1,
        tableType: 'page', pageRow: -1, segRow: -1,
        phys: null, expr: '', memFrame: -1, memOff: 0,
        checks: [], error: false, logic: 0
      }, o));
    }

    if (m === 'paging') {
      var p = v[0], d = v[1], b = PAGE_TBL[p];
      var tlb = cloneTlb(TLB0);
      var logic = p * 1024 + d;
      add({
        active: 0, logic: logic,
        parts: [['页号 p', p, pad(p, 3) + '（3 位）'], ['页内偏移 d', d, pad(d, 10) + '（10 位）'], ['页大小', '1 KB', '1024 B']],
        bits: '逻辑地址 = ' + logic + ' = 二进制 ' + pad(p, 3) + ' ' + pad(d, 10),
        desc: '逻辑地址由页号与页内偏移两部分组成：页号占高 3 位，偏移占低 10 位。地址 ' + logic + ' 落在第 ' + p + ' 页内的第 ' + d + ' 字节。',
        checks: [['页号是否越界', 'p = ' + p + ' < 8 ✓', 'ok'], ['偏移是否越界', 'd = ' + d + ' < 1024 ✓', 'ok']],
        tlb: cloneTlb(tlb)
      });
      var hitIdx = -1;
      for (var i = 0; i < tlb.length; i++) if (tlb[i][0] === p) hitIdx = i;
      if (hitIdx >= 0) {
        add({
          active: 1, done: [0], logic: logic, tlb: cloneTlb(tlb), tlbHit: true, tlbHitIdx: hitIdx,
          desc: '先查快表 TLB：第 ' + (hitIdx + 1) + ' 项命中！页 ' + p + ' 对应的页框号是 ' + tlb[hitIdx][1] + '。命中后不必访问内存中的页表。',
          checks: [['TLB 查询', '命中：页 ' + p + ' → 页框 ' + tlb[hitIdx][1], 'ok'], ['本次访存次数', '快表命中，仅需访问内存 1 次', 'ok']]
        });
        add({
          active: 2, done: [0, 1], logic: logic, tlb: cloneTlb(tlb), tlbHit: true, tlbHitIdx: hitIdx, pageRow: p,
          desc: '页表第 ' + p + ' 项同样记录页框号 ' + b + '，与快表一致；本次因 TLB 命中而跳过这一步的访存。',
          checks: [['页表访问', '因 TLB 命中而省略（节省一次访存）', 'ok'], ['页表第 ' + p + ' 项', '页框号 ' + b, 'ok']]
        });
      } else {
        add({
          active: 1, done: [0], logic: logic, tlb: cloneTlb(tlb), tlbHit: false,
          desc: '先查快表 TLB：没有页 ' + p + ' 的映射（未命中）。必须再到内存中查页表，这多花一次访存。',
          checks: [['TLB 查询', '未命中：TLB 中只有页 ' + tlb.map(function (x) { return x[0]; }).join('、'), 'bad']]
        });
        add({
          active: 2, done: [0, 1], logic: logic, tlb: cloneTlb(tlb), tlbHit: false, pageRow: p,
          desc: '查内存中的页表：第 ' + p + ' 项给出页框号 ' + b + '。页表由操作系统维护，每个进程都有自己的页表。',
          checks: [['页表第 ' + p + ' 项', '页框号 ' + b, 'ok'], ['页框范围', b + ' < 8 ✓', 'ok']]
        });
        var wasFull = tlb.length >= 3;
        tlb.push([p, b]);
        if (tlb.length > 3) tlb.shift();
        add({
          active: 2, done: [0, 1], logic: logic, tlb: cloneTlb(tlb), tlbFresh: p, pageRow: p, tlbHit: false,
          desc: '把映射（页 ' + p + ' → 页框 ' + b + '）写入 TLB' + (wasFull ? '，并淘汰最早装入的一项' : '') + '。此后再次访问页 ' + p + ' 即可快表命中。',
          checks: [['TLB 更新', '写入 页 ' + p + ' → 页框 ' + b, 'ok'], ['本次访存次数', 'TLB 未命中，共需 2 次访存', 'bad']]
        });
      }
      var pa = b * 1024 + d;
      add({
        active: 3, done: [0, 1, 2], logic: logic, tlb: cloneTlb(tlb), tlbHit: hitIdx >= 0, tlbFresh: -1, pageRow: p,
        phys: pa, expr: 'PA = 页框 ' + b + ' × 1024 + 偏移 ' + d + ' = ' + pa,
        desc: '拼接物理地址：把页框号 b = ' + b + ' 作为高位，页内偏移 d = ' + d + ' 原样作为低位，得到物理地址 ' + pa + '。页内偏移在转换中保持不变。',
        checks: [['页框号 b', String(b), 'ok'], ['物理地址 PA', String(pa), 'ok']]
      });
      add({
        active: 4, done: [0, 1, 2, 3], logic: logic, tlb: cloneTlb(tlb), tlbHit: hitIdx >= 0, pageRow: p,
        phys: pa, expr: 'PA = ' + pa + ' = 页框 ' + b + ' + 偏移 ' + d,
        memFrame: b, memOff: d,
        desc: '用物理地址访问主存：定位到页框 ' + b + '，再顺着偏移 ' + d + ' 找到目标单元，完成本次访存。',
        checks: [['目标页框', String(b), 'ok'], ['页内偏移', String(d), 'ok']]
      });
      return out;
    }

    if (m === 'segment') {
      var s = v[0], off = v[1], seg = SEGS[s], segLogic = s * 1024 + off;
      add({
        active: 0, logic: segLogic, tableType: 'seg', segRow: s,
        parts: [['段号 s', s, pad(s, 2) + '（2 位）'], ['段内偏移 d', off, pad(off, 10) + '（10 位）']],
        bits: '逻辑地址 = ' + segLogic + ' = 二进制 ' + pad(s, 2) + ' ' + pad(off, 10),
        desc: '分段地址由段号与段内偏移组成。段是用户可见的逻辑单位（如代码段、数据段），各段长度不固定，因此必须同时保存基址与段长。',
        checks: [['段号是否越界', 's = ' + s + ' < 4 ✓', 'ok'], ['段内偏移', 'd = ' + off, 'ok']]
      });
      add({
        active: 1, done: [0], logic: segLogic, tableType: 'seg', segRow: s,
        desc: '查段表第 ' + s + ' 项：该段在内存中的起始基址为 ' + seg.base + '，段长为 ' + seg.len + ' 字节。',
        checks: [['段表第 ' + s + ' 项', '基址 ' + seg.base + '，段长 ' + seg.len, 'ok']]
      });
      var inRange = off < seg.len;
      add({
        active: 2, done: [0, 1], logic: segLogic, tableType: 'seg', segRow: s, error: !inRange,
        desc: '越界检查：段内偏移 ' + off + (inRange ? ' < 段长 ' + seg.len + '，地址合法。' : ' ≥ 段长 ' + seg.len + '，超出该段范围，触发地址越界中断，转换终止。'),
        checks: [['越界检查', off + (inRange ? ' < ' : ' ≥ ') + seg.len + (inRange ? ' ✓' : ' ✗ 越界'), inRange ? 'ok' : 'bad']]
      });
      if (!inRange) return out;
      var pa2 = seg.base + off;
      add({
        active: 3, done: [0, 1, 2], logic: segLogic, tableType: 'seg', segRow: s,
        phys: pa2, expr: 'PA = 基址 ' + seg.base + ' + 偏移 ' + off + ' = ' + pa2,
        desc: '拼接物理地址：段基址与段内偏移相加，PA = ' + seg.base + ' + ' + off + ' = ' + pa2 + '。注意分段的偏移不与段号拼位，而是与基址相加。',
        checks: [['物理地址 PA', String(pa2), 'ok']]
      });
      add({
        active: 4, done: [0, 1, 2, 3], logic: segLogic, tableType: 'seg', segRow: s,
        phys: pa2, expr: 'PA = ' + pa2,
        memFrame: Math.floor(pa2 / 1024), memOff: pa2 % 1024,
        desc: '访问主存：物理地址 ' + pa2 + ' 位于页框 ' + Math.floor(pa2 / 1024) + ' 的第 ' + (pa2 % 1024) + ' 字节处。',
        checks: [['目标页框', String(Math.floor(pa2 / 1024)), 'ok'], ['框内偏移', String(pa2 % 1024), 'ok']]
      });
      return out;
    }

    // 段页式
    var g = v[0], gp = v[1], gd = v[2], tbl = SEGPAGES[g], gb = tbl[gp];
    var gLogic = g * 4096 + gp * 1024 + gd;
    add({
      active: 0, logic: gLogic, tableType: 'segpage', segRow: g, pageRow: gp,
      parts: [['段号 s', g, pad(g, 2) + '（2 位）'], ['段内页号 p', gp, pad(gp, 2) + '（2 位）'], ['页内偏移 d', gd, pad(gd, 10) + '（10 位）']],
      bits: '逻辑地址 = ' + gLogic + ' = 二进制 ' + pad(g, 2) + ' ' + pad(gp, 2) + ' ' + pad(gd, 10),
      desc: '段页式地址分三段：段号指出属于哪个段，段内页号指出段内第几页，页内偏移指出页内第几字节。它兼顾分段的用户可见性与分页的离散分配。',
      checks: [['段号是否越界', 's = ' + g + ' < 4 ✓', 'ok'], ['页内偏移', 'd = ' + gd + ' < 1024 ✓', 'ok']]
    });
    add({
      active: 1, done: [0], logic: gLogic, tableType: 'segpage', segRow: g, pageRow: gp,
      desc: '先查段表第 ' + g + ' 项，得到该段的页表起始位置与页表长度 ' + tbl.length + ' 项。段表项不再直接给出内存基址，而是给出该段的页表。',
      checks: [['段表第 ' + g + ' 项', '页表长度 ' + tbl.length + ' 项', 'ok']]
    });
    var gOk = gp < tbl.length;
    add({
      active: 2, done: [0, 1], logic: gLogic, tableType: 'segpage', segRow: g, pageRow: gp, error: !gOk,
      desc: '段长检查：段内页号 ' + gp + (gOk ? ' < 页表长度 ' + tbl.length + '，合法。' : ' ≥ 页表长度 ' + tbl.length + '，越界，触发中断，转换终止。'),
      checks: [['段内页号检查', gp + (gOk ? ' < ' : ' ≥ ') + tbl.length + (gOk ? ' ✓' : ' ✗ 越界'), gOk ? 'ok' : 'bad']]
    });
    if (!gOk) return out;
    add({
      active: 3, done: [0, 1, 2], logic: gLogic, tableType: 'segpage', segRow: g, pageRow: gp,
      desc: '查第 ' + g + ' 段的页表：第 ' + gp + ' 项给出页框号 ' + gb + '。段页式每段的页表是独立的，因此不同段可以有相同段内页号而映射到不同页框。',
      checks: [['段 ' + g + ' 页表第 ' + gp + ' 项', '页框号 ' + gb, 'ok']]
    });
    var gpa = gb * 1024 + gd;
    add({
      active: 4, done: [0, 1, 2, 3], logic: gLogic, tableType: 'segpage', segRow: g, pageRow: gp,
      phys: gpa, expr: 'PA = 页框 ' + gb + ' × 1024 + 偏移 ' + gd + ' = ' + gpa,
      desc: '拼接物理地址：页框号 ' + gb + ' 与页内偏移 ' + gd + ' 拼成物理地址 ' + gpa + '。',
      checks: [['物理地址 PA', String(gpa), 'ok']]
    });
    add({
      active: 5, done: [0, 1, 2, 3, 4], logic: gLogic, tableType: 'segpage', segRow: g, pageRow: gp,
      phys: gpa, expr: 'PA = ' + gpa,
      memFrame: gb, memOff: gd,
      desc: '访问主存：物理地址 ' + gpa + ' 映射到页框 ' + gb + ' 的第 ' + gd + ' 字节。整个转换经过段表、页表两次查表。',
      checks: [['目标页框', String(gb), 'ok'], ['框内偏移', String(gd), 'ok']]
    });
    return out;
  }

  function render() {
    if (!steps.length) return;
    var s = steps[idx], cfg = MODES[s.mode];
    el.modeName.textContent = cfg.name;
    el.logic.textContent = '0x' + s.logic.toString(16).toUpperCase() + '（' + s.logic + '）';
    el.cur.textContent = idx + 1;
    el.total.textContent = steps.length;
    el.desc.textContent = s.desc;

    el.flow.innerHTML = cfg.nodes.map(function (n, i) {
      var cls = i === s.active ? ' active' : (s.done.indexOf(i) >= 0 ? ' done' : '');
      return '<span class="pg-node' + cls + '">' + n + '</span>' + (i < cfg.nodes.length - 1 ? '<span class="pg-fa">→</span>' : '');
    }).join('');

    el.addr.innerHTML = s.parts.map(function (p) {
      return '<div class="pg-seg hot"><div class="pg-sl">' + p[0] + '</div><div class="pg-sv">' + p[1] + '</div><div class="pg-sb">' + p[2] + '</div></div>';
    }).join('') + '<div class="pg-seg"><div class="pg-sl">地址二进制拆分</div><div class="pg-sb" style="margin-top:6px;font-size:11px">' + s.bits + '</div></div>';

    if (s.tableType === 'seg') {
      el.tableName.textContent = '段表 Segment Table';
      el.table.innerHTML = '<table><thead><tr><th>段号</th><th>基址</th><th>段长</th></tr></thead><tbody>' +
        SEGS.map(function (g, i) {
          return '<tr class="' + (s.segRow === i ? 'hot' : '') + '"><td>' + i + '</td><td>' + g.base + '</td><td>' + g.len + '</td></tr>';
        }).join('') + '</tbody></table>';
    } else if (s.tableType === 'segpage') {
      el.tableName.textContent = '该段的页表（段 ' + Math.max(0, s.segRow) + '）';
      var gt = SEGPAGES[Math.max(0, s.segRow)];
      el.table.innerHTML = '<table><thead><tr><th>段内页号</th><th>页框号</th></tr></thead><tbody>' +
        gt.map(function (b, i) {
          return '<tr class="' + (s.pageRow === i ? 'hot' : '') + '"><td>' + i + '</td><td>' + b + '</td></tr>';
        }).join('') + '</tbody></table>' + (s.error ? '<div class="pg-mut" style="margin-top:8px;color:#A83C38">段内页号越界：该段只有 ' + gt.length + ' 页</div>' : '');
    } else {
      el.tableName.textContent = '页表 Page Table';
      el.table.innerHTML = '<table><thead><tr><th>页号</th><th>页框号</th></tr></thead><tbody>' +
        PAGE_TBL.map(function (b, i) {
          return '<tr class="' + (s.pageRow === i ? 'hot' : '') + '"><td>' + i + '</td><td>' + b + '</td></tr>';
        }).join('') + '</tbody></table>';
    }

    if (s.mode === 'paging') {
      el.tlb.innerHTML = s.tlb.map(function (e, i) {
        var cls = (s.tlbHit && s.tlbHitIdx === i) ? ' hit' : (s.tlbFresh === e[0] ? ' fresh' : '');
        return '<div class="pg-tlb-item' + cls + '">页 ' + e[0] + ' <span style="color:var(--accent)">→</span> 页框 ' + e[1] + '</div>';
      }).join('') + '<div class="pg-mut" style="margin-top:6px">最多缓存 3 项，满时淘汰最早装入的项。</div>';
    } else {
      el.tlb.innerHTML = '<div class="pg-mut">快表 TLB 缓存最近使用过的页表项（分页模式下演示命中/未命中）。段式与段页式同样可以用快表缓存段表项和页表项，此处聚焦地址结构与查表路径。</div>';
    }

    var memHtml = '';
    for (var f = 0; f < 8; f++) {
      var isTarget = s.memFrame === f;
      var cls = isTarget ? (s.error ? ' target err' : ' target') : '';
      memHtml += '<div class="pg-frame' + cls + '"><div class="pg-fid">页框 ' + f + '</div><div class="pg-fv">' + framePage(f) + '</div><div class="pg-fi">' + (isTarget ? '偏移 d = ' + s.memOff : '1 KB') + '</div></div>';
    }
    el.mem.innerHTML = memHtml;

    el.paBox.classList.toggle('err', s.error);
    el.phys.textContent = s.phys === null ? '—' : s.phys;
    el.expr.textContent = s.error ? '地址越界，无法形成物理地址' : s.expr;
    el.checks.innerHTML = s.checks.map(function (c) {
      var color = c[2] === 'ok' ? '#2F7A4B' : '#A83C38';
      return '<tr><td>' + c[0] + '</td><td style="color:' + color + '">' + c[1] + '</td></tr>';
    }).join('');

    el.prev.disabled = idx === 0;
    el.next.disabled = idx === steps.length - 1;
  }

  function renderInputs() {
    var cfg = MODES[mode];
    el.inputs.innerHTML = cfg.labels.map(function (l, i) {
      var max = (mode === 'paging') ? (i === 0 ? 7 : 1023) : (mode === 'segment' ? (i === 0 ? 3 : 1023) : (i === 2 ? 1023 : 3));
      return '<label class="pg-field">' + l + '<input type="number" class="pg-num" data-i="' + i + '" min="0" max="' + max + '" value="' + vals[i] + '"></label>';
    }).join('') +
      '<button type="button" class="pg-btn" id="pgGo">转换 →</button>' +
      '<button type="button" class="pg-btn ghost" id="pgExample">TLB 命中示例（页 1）</button>';
    el.note.textContent = cfg.note;
  }

  function readVals() {
    root.querySelectorAll('.pg-num').forEach(function (inp) {
      var i = parseInt(inp.dataset.i, 10);
      var max = (mode === 'paging') ? (i === 0 ? 7 : 1023) : (mode === 'segment' ? (i === 0 ? 3 : 1023) : (i === 2 ? 1023 : 3));
      var n = parseInt(inp.value, 10);
      if (isNaN(n)) n = MODES[mode].defaults[i];
      vals[i] = Math.max(0, Math.min(max, n));
      inp.value = vals[i];
    });
  }

  function rebuild() {
    steps = simulate(mode, vals);
    idx = 0;
    render();
  }

  function stop() { if (timer) { clearInterval(timer); timer = null; } el.play.textContent = '▶'; }
  function play() {
    if (timer) { stop(); return; }
    if (idx >= steps.length - 1) idx = 0;
    el.play.textContent = '❚❚';
    timer = setInterval(function () {
      if (idx >= steps.length - 1) { stop(); return; }
      idx++; render();
    }, 950 / speed);
  }

  root.querySelectorAll('.algo-tab').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.algo-tab').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      mode = b.dataset.mode;
      vals = MODES[mode].defaults.slice();
      stop(); renderInputs(); rebuild();
    });
  });
  el.inputs.addEventListener('click', function (e) {
    if (e.target.id === 'pgGo') { readVals(); stop(); rebuild(); }
    else if (e.target.id === 'pgExample') {
      mode = 'paging'; vals = [1, 356];
      root.querySelectorAll('.algo-tab').forEach(function (x) { x.classList.toggle('on', x.dataset.mode === 'paging'); });
      stop(); renderInputs(); rebuild();
    }
  });
  el.inputs.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && e.target.classList.contains('pg-num')) { readVals(); stop(); rebuild(); }
  });
  el.play.addEventListener('click', play);
  el.prev.addEventListener('click', function () { stop(); if (idx > 0) { idx--; render(); } });
  el.next.addEventListener('click', function () { stop(); if (idx < steps.length - 1) { idx++; render(); } });
  el.reset.addEventListener('click', function () { stop(); idx = 0; render(); });
  root.querySelectorAll('.speed-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.speed-btn').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on'); speed = parseFloat(b.dataset.speed);
      if (timer) { stop(); play(); }
    });
  });

  renderInputs();
  rebuild();
})();
