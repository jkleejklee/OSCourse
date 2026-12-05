/* ============================================================
   文件物理结构 · 交互式动画演示
   连续分配 / 链接分配 / 索引分配：块分配与随机访问定位
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel');
  if (!root) return;

  var $ = function (id) { return document.getElementById(id); };
  var N = 12, F = 5;
  var LABEL = {
    contig: '连续分配 Contiguous',
    linked: '链接分配 Linked',
    indexed: '索引分配 Indexed'
  };
  var SHORT = { contig: '连续分配', linked: '链接分配', indexed: '索引分配' };
  // 三种方式各自的文件布局（逻辑块 0..4 对应的物理块）
  var LAYOUT = {
    contig: { start: 2, blocks: [2, 3, 4, 5, 6] },
    linked: { blocks: [1, 4, 7, 9, 11], next: [4, 7, 9, 11, -1] },
    indexed: { blocks: [0, 3, 5, 8, 10], index: 6 }
  };
  var SEQ = [3, 0, 4]; // 随机访问的逻辑块序列，用于对比定位开销

  var mode = 'contig', steps = [], idx = 0, timer = null, speed = 1;

  var el = {
    allocName: $('allocName'), fsPhase: $('fsPhase'),
    diskGrid: $('diskGrid'), fcbBox: $('fcbBox'), idxBox: $('idxBox'),
    fsAccess: $('fsAccess'), ioCount: $('ioCount'),
    stepCur: $('stepCur'), stepTotal: $('stepTotal'), stepDesc: $('stepDesc'),
    statBody: $('statBody'),
    btnReset: $('btnReset'), btnPrev: $('btnPrev'), btnPlay: $('btnPlay'), btnNext: $('btnNext')
  };

  // ---------- 模拟：生成每一步快照 ----------
  function blank() {
    var a = [];
    for (var i = 0; i < N; i++) a.push({ t: 0, txt: '空闲', hi: false });
    return a;
  }
  function copyBlocks(b) {
    return b.map(function (o) { return { t: o.t, txt: o.txt, hi: o.hi }; });
  }
  function clearHi(b) { b.forEach(function (o) { o.hi = false; }); }

  function simulate(m) {
    var snaps = [], L = LAYOUT[m], blocks = blank(), fcb = [], idxArr = null;
    var totalIO = 0;

    function snap(desc, phase, access) {
      snaps.push({
        desc: desc, phase: phase,
        blocks: copyBlocks(blocks),
        fcb: fcb.map(function (x) { return { k: x.k, v: x.v }; }),
        idx: idxArr ? idxArr.slice() : null,
        io: totalIO,
        access: access || null
      });
    }

    if (m === 'contig') {
      fcb = [{ k: '文件名', v: 'test.dat' }, { k: '起始块号', v: '—' }, { k: '块数', v: '—' }];
    } else if (m === 'linked') {
      fcb = [{ k: '文件名', v: 'test.dat' }, { k: '首块号', v: '—' }, { k: '末块号', v: '—' }];
    } else {
      fcb = [{ k: '文件名', v: 'test.dat' }, { k: '索引块号', v: '—' }, { k: '块数', v: '—' }];
    }
    snap('初始状态：磁盘共 12 个物理块，全部空闲。现在为文件 test.dat（5 个逻辑块）分配存储空间。', '准备', null);

    // ===== 阶段一：块分配 =====
    if (m === 'contig') {
      for (var k = 0; k < F; k++) {
        clearHi(blocks);
        var p = L.start + k;
        blocks[p] = { t: 1, txt: '逻辑块 ' + k, hi: true };
        fcb = [{ k: '文件名', v: 'test.dat' }, { k: '起始块号', v: String(L.start) }, { k: '块数', v: String(k + 1) }];
        snap('分配物理块 ' + p + ' 存放逻辑块 ' + k + '：连续分配要求整块区域相邻，起始块定为 ' + L.start + '。', '分配', null);
      }
      clearHi(blocks);
      snap('分配完成：文件独占块 ' + L.start + '~' + (L.start + F - 1) + '。FCB 只需记录起始块号与块数，不需额外空间。', '分配完成', null);
    } else if (m === 'linked') {
      for (var k2 = 0; k2 < F; k2++) {
        clearHi(blocks);
        var p2 = L.blocks[k2], last = (k2 === F - 1);
        blocks[p2] = {
          t: last ? 1 : 2,
          txt: last ? ('逻辑块' + k2 + '（链尾）') : ('逻辑块' + k2 + ' →' + L.next[k2]),
          hi: true
        };
        if (k2 > 0) {
          var prev = L.blocks[k2 - 1];
          blocks[prev].t = 2;
          blocks[prev].txt = '逻辑块' + (k2 - 1) + ' →' + p2;
          blocks[prev].hi = false;
        }
        fcb = [{ k: '文件名', v: 'test.dat' }, { k: '首块号', v: String(L.blocks[0]) }, { k: '末块号', v: String(p2) }];
        snap('分配物理块 ' + p2 + ' 存放逻辑块 ' + k2 + (last ? '：链尾块的指针置 -1。' : '：块内写入下一块号 ' + L.next[k2] + '，把链续下去。'), '分配', null);
      }
      clearHi(blocks);
      snap('分配完成：数据块可以分散在任意位置，靠块内的隐式指针串成一条链，FCB 只记录首块号。', '分配完成', null);
    } else {
      idxArr = [];
      for (var k3 = 0; k3 < F; k3++) {
        clearHi(blocks);
        var p3 = L.blocks[k3];
        idxArr[k3] = p3;
        blocks[p3] = { t: 1, txt: '逻辑块 ' + k3, hi: true };
        fcb = [{ k: '文件名', v: 'test.dat' }, { k: '索引块号', v: '构建中…' }, { k: '块数', v: String(k3 + 1) }];
        snap('分配数据块 ' + p3 + ' 存放逻辑块 ' + k3 + '，同时在索引表第 ' + k3 + ' 项登记块号 ' + p3 + '（索引块尚未写入磁盘）。', '分配', null);
      }
      clearHi(blocks);
      blocks[L.index] = { t: 3, txt: '索引块', hi: true };
      fcb = [{ k: '文件名', v: 'test.dat' }, { k: '索引块号', v: String(L.index) }, { k: '块数', v: String(F) }];
      snap('分配索引块 ' + L.index + '：把 5 个数据块号集中写入其中；FCB 只需记录索引块号。', '分配完成', null);
      clearHi(blocks);
      snap('分配完成：数据块可完全分散，随机访问通过先查索引块再取数据块实现。', '分配完成', null);
    }

    // ===== 阶段二：随机访问逻辑块 3、0、4 =====
    for (var q = 0; q < SEQ.length; q++) {
      var target = SEQ[q];
      if (m === 'contig') {
        var pa = L.start + target;
        clearHi(blocks); blocks[pa].hi = true; totalIO += 1;
        snap('随机读逻辑块 ' + target + '：物理块号 = 起始块 ' + L.start + ' + ' + target + ' = ' + pa + '，一次磁盘 I/O 直接命中。', '访问', {
          logical: target, path: [pa], how: '起始块号 + 逻辑块号 = ' + pa, io: 1, ok: true
        });
      } else if (m === 'linked') {
        var cur = L.blocks[0], path = [];
        for (var hop = 0; hop <= target; hop++) {
          clearHi(blocks); blocks[cur].hi = true; path.push(cur); totalIO += 1;
          snap('随机读逻辑块 ' + target + '：沿指针链走第 ' + hop + ' 跳，到达物理块 ' + cur + '（逻辑块 ' + hop + '）。', '访问', {
            logical: target, path: path.slice(),
            how: '从首块出发，沿块内指针逐块后移，必须走完前 ' + target + ' 块',
            io: path.length, ok: hop === target
          });
          if (hop < target) cur = L.next[hop];
        }
      } else {
        clearHi(blocks); blocks[L.index].hi = true; totalIO += 1;
        snap('随机读逻辑块 ' + target + '：先读索引块 ' + L.index + '，取第 ' + target + ' 项得到数据块号 ' + L.blocks[target] + '。', '访问', {
          logical: target, path: [L.index], how: '读索引块，查第 ' + target + ' 项 → 块 ' + L.blocks[target], io: 1, ok: false
        });
        clearHi(blocks); blocks[L.blocks[target]].hi = true; totalIO += 1;
        snap('随机读逻辑块 ' + target + '：按索引项访问数据块 ' + L.blocks[target] + '，两次磁盘 I/O 完成定位。', '访问', {
          logical: target, path: [L.index, L.blocks[target]], how: '索引块 → 数据块 ' + L.blocks[target], io: 2, ok: true
        });
      }
    }
    clearHi(blocks);
    snap('演示结束：本次累计磁盘 I/O ' + totalIO + ' 次。切换分配方式，对比随机访问的路径长度与扩展开销。', '完成', null);
    return snaps;
  }

  // ---------- 渲染 ----------
  function render() {
    if (!steps.length) return;
    var s = steps[idx];
    el.allocName.textContent = LABEL[mode];
    el.fsPhase.textContent = s.phase;
    el.stepCur.textContent = idx + 1;
    el.stepTotal.textContent = steps.length;
    el.stepDesc.textContent = s.desc;
    el.ioCount.textContent = s.io;

    el.diskGrid.innerHTML = s.blocks.map(function (b, i) {
      return '<div class="f1-blk t' + b.t + (b.hi ? ' hi' : '') + '">' +
        '<span class="f1-bno">' + i + '</span><span class="f1-btxt">' + b.txt + '</span></div>';
    }).join('');

    el.fcbBox.innerHTML = s.fcb.map(function (x) {
      return '<div class="f1-kv"><span>' + x.k + '</span><b>' + x.v + '</b></div>';
    }).join('');

    if (s.idx) {
      el.idxBox.innerHTML = '<div class="f1-idx-title">索引块内容（块 ' + LAYOUT.indexed.index + '）</div>' +
        '<div class="f1-idx-row">' + s.idx.map(function (v, k) {
          return '<div class="f1-idx-cell"><span>[' + k + ']</span><b>' + v + '</b></div>';
        }).join('') + '</div>';
    } else {
      el.idxBox.innerHTML = '<div class="f1-idx-none">当前分配方式不使用索引块</div>';
    }

    if (s.access) {
      var a = s.access;
      var pathHTML = a.path.map(function (p, k) {
        var hit = (k === a.path.length - 1 && a.ok);
        return '<span class="f1-hop' + (hit ? ' hit' : '') + '">块 ' + p + '</span>';
      }).join('<span class="f1-arrow">→</span>');
      el.fsAccess.innerHTML = '<div class="f1-ac-head">随机访问逻辑块 <b>' + a.logical + '</b> · 本次 <b>' + a.io + '</b> 次磁盘 I/O</div>' +
        '<div class="f1-path">' + pathHTML + '</div><div class="f1-how">' + a.how + '</div>';
    } else {
      el.fsAccess.innerHTML = '<span class="f1-muted">尚未开始块访问 —— 点击播放或下一步</span>';
    }

    var rows = [
      ['分配方式', SHORT[mode], '决定 FCB 中存放的定位信息'],
      ['当前阶段', s.phase, s.access ? '正在访问逻辑块 ' + s.access.logical : '块分配 / 初始化'],
      ['FCB 内容', s.fcb.map(function (x) { return x.k + '=' + x.v; }).join('；'), '文件控制块（目录项）记录的信息'],
      ['定位路径', s.access ? s.access.path.join(' → ') : '—', '舞台中高亮的块即本步访问的物理块'],
      ['本次磁盘 I/O', s.access ? String(s.access.io) : '—', '连续 1 次 · 链接 i+1 次 · 索引 2 次'],
      ['累计磁盘 I/O', String(s.io), '本次演示累计访问磁盘次数']
    ];
    el.statBody.innerHTML = rows.map(function (r) {
      return '<tr><td>' + r[0] + '</td><td><b>' + r[1] + '</b></td><td>' + r[2] + '</td></tr>';
    }).join('');

    el.btnPrev.disabled = idx === 0;
    el.btnNext.disabled = idx === steps.length - 1;
  }

  function rebuild() {
    steps = simulate(mode);
    idx = 0;
    render();
  }
  function stop() { if (timer) { clearInterval(timer); timer = null; } el.btnPlay.textContent = '▶'; }
  function play() {
    if (timer) { stop(); return; }
    if (idx >= steps.length - 1) idx = 0;
    el.btnPlay.textContent = '❚❚';
    timer = setInterval(function () {
      if (idx >= steps.length - 1) { stop(); return; }
      idx++; render();
    }, 900 / speed);
  }

  // ---------- 事件 ----------
  document.querySelectorAll('.algo-tab').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('.algo-tab').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      mode = b.dataset.algo;
      stop(); rebuild();
    });
  });
  el.btnPlay.addEventListener('click', play);
  el.btnPrev.addEventListener('click', function () { stop(); if (idx > 0) { idx--; render(); } });
  el.btnNext.addEventListener('click', function () { stop(); if (idx < steps.length - 1) { idx++; render(); } });
  el.btnReset.addEventListener('click', function () { stop(); idx = 0; render(); });
  document.querySelectorAll('.speed-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('.speed-btn').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on'); speed = parseFloat(b.dataset.speed);
      if (timer) { stop(); play(); }
    });
  });

  rebuild();
})();
