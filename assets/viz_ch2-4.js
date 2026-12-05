/* ============================================================
   死锁 · 银行家算法安全序列检测（原生 JS，无依赖）
   情形：初始状态 / P1 请求 (1,0,0) / P4 请求 (3,3,0)
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel.bk-viz');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };

  var BASE = {
    max: [[7, 5, 3], [3, 2, 2], [9, 0, 2], [2, 2, 2], [4, 3, 3]],
    alloc: [[0, 1, 0], [2, 0, 0], [3, 0, 2], [2, 1, 1], [0, 0, 2]],
    avail: [3, 3, 2],
    total: [10, 5, 7]
  };
  var SC = {
    init: { label: '初始状态', req: null },
    p1: { label: 'P1 请求 (1,0,0)', req: { p: 1, v: [1, 0, 0] } },
    p4: { label: 'P4 请求 (3,3,0)', req: { p: 4, v: [3, 3, 0] } }
  };
  var RN = ['A', 'B', 'C'];

  var el = {
    avail: $('bkAvail'), work: $('bkWork'), workBox: $('bkWorkBox'), round: $('bkRound'),
    phase: $('bkPhase'), rows: $('bkRows'), seq: $('bkSeq'), reqInfo: $('bkReqInfo'),
    cmp: $('bkCompare'), result: $('bkResult'), desc: $('bkDesc'),
    cur: $('bkCur'), total: $('bkTotal'),
    reset: $('bkReset'), prev: $('bkPrev'), play: $('bkPlay'), next: $('bkNext')
  };

  var scenario = 'init', steps = [], idx = 0, timer = null, speed = 1;

  function cp(m) { return m.map(function (r) { return r.slice(); }); }
  function fmt(a) { return '(' + a.join(', ') + ')'; }
  function needOf(max, alloc) {
    return max.map(function (r, i) { return r.map(function (v, j) { return v - alloc[i][j]; }); });
  }
  function le(a, b) { return a[0] <= b[0] && a[1] <= b[1] && a[2] <= b[2]; }
  function names(seq) { return '<' + seq.map(function (i) { return 'P' + i; }).join(', ') + '>'; }

  // 由当前状态生成一份完整快照
  function ctx(o) {
    var s = Object.assign({}, o);
    s.max = cp(o.max); s.alloc = cp(o.alloc); s.need = cp(o.need);
    s.avail = o.avail.slice(); s.work = o.work.slice();
    s.finish = o.finish.slice(); s.seq = o.seq.slice();
    if (o.reqInfo) s.reqInfo = Object.assign({}, o.reqInfo);
    return s;
  }

  function simulate(key) {
    var sc = SC[key];
    var max = cp(BASE.max), alloc = cp(BASE.alloc), avail = BASE.avail.slice();
    var need = needOf(max, alloc), work = avail.slice();
    var finish = [false, false, false, false, false], seq = [], round = 0, reqInfo = null;
    var out = [];

    function add(extra) {
      out.push(ctx(Object.assign({
        max: max, alloc: alloc, need: need, avail: avail, work: work,
        finish: finish, seq: seq, round: round, reqInfo: reqInfo,
        phase: '', desc: '', check: null, cmp: null, granted: null,
        flashRow: -1, result: null, expr: ''
      }, extra)));
    }

    add({
      phase: '准备',
      desc: '系统中 5 个进程共享 A、B、C 三类资源。Need = Max − Allocation，当前 Available = ' + fmt(avail) + '。先计算每个进程的 Need，再执行安全性算法。'
    });

    if (sc.req) {
      var p = sc.req.p, v = sc.req.v;
      reqInfo = { p: p, v: v.slice(), okNeed: null, okAvail: null, applied: false, revoked: false };
      add({ phase: '请求检查', desc: 'P' + p + ' 发出请求 Request = ' + fmt(v) + '。银行家算法不立即分配，先检查请求是否合法、当前资源是否够用。' });

      var okNeed = le(v, need[p]);
      reqInfo.okNeed = okNeed;
      add({
        phase: '请求检查',
        desc: '检查 Request ≤ Need：' + fmt(v) + ' ≤ ' + fmt(need[p]) + ' → ' + (okNeed ? '各分量均满足，请求合法。' : '存在分量超出最大需求，请求非法，直接拒绝。')
      });
      if (!okNeed) {
        add({ phase: '结果', result: 'unsafe', desc: '请求非法：P' + p + ' 申请的资源超过其尚需量 Need，银行家算法拒绝该请求，系统状态不变。' });
        return out;
      }

      var okAvail = le(v, avail);
      reqInfo.okAvail = okAvail;
      add({
        phase: '请求检查',
        desc: '检查 Request ≤ Available：' + fmt(v) + ' ≤ ' + fmt(avail) + ' → ' + (okAvail ? '当前可用资源足够，可以进行试分配。' : '可用资源不足，P' + p + ' 必须等待。')
      });
      if (!okAvail) {
        add({ phase: '结果', result: 'unsafe', desc: '可用资源不足，请求暂不批准，P' + p + ' 等待；系统状态不变。' });
        return out;
      }

      for (var j = 0; j < 3; j++) {
        avail[j] -= v[j];
        alloc[p][j] += v[j];
        need[p][j] -= v[j];
      }
      reqInfo.applied = true;
      work = avail.slice();
      add({
        phase: '试分配', flashRow: p,
        desc: '试分配：Available 减去 Request，Allocation 第 ' + p + ' 行加上 Request，Need 第 ' + p + ' 行减去 Request（表中已标黄）。现在对新状态做安全性检查，若不安全则必须撤销。'
      });
    }

    work = avail.slice();
    add({
      phase: '安全性算法',
      desc: '安全性算法开始：令 Work = Available = ' + fmt(work) + '，所有 Finish = false。每轮从 P0 到 P4 顺序扫描，找第一个 Need ≤ Work 且尚未完成的进程。'
    });

    var guard = 0;
    while (seq.length < 5 && guard++ < 10) {
      var found = -1;
      for (var i = 0; i < 5; i++) {
        if (finish[i]) continue;
        var cmp = need[i].map(function (x, k) { return x <= work[k]; });
        var detail = RN.map(function (r, k) {
          return r + '：' + need[i][k] + (cmp[k] ? ' ≤ ' : ' > ') + work[k] + (cmp[k] ? ' ✓' : ' ✗');
        }).join('，');
        add({
          phase: '安全性算法', check: i, cmp: cmp,
          desc: '第 ' + (round + 1) + ' 轮：检查 P' + i + '，Need = ' + fmt(need[i]) + '，Work = ' + fmt(work) + '。' + detail + '。' + (cmp.every(Boolean) ? '满足！选中该进程。' : '尚不能满足，继续检查下一个。')
        });
        if (cmp.every(Boolean)) { found = i; break; }
      }
      if (found < 0) {
        add({
          phase: '结果', result: 'unsafe',
          desc: '本轮扫描后没有任何进程的 Need ≤ Work，算法终止：不存在安全序列，当前状态不安全。' + (sc.req ? '必须撤销刚才的试分配并拒绝 P' + sc.req.p + ' 的请求。' : '')
        });
        if (sc.req) {
          alloc = cp(BASE.alloc);
          need = needOf(BASE.max, BASE.alloc);
          avail = BASE.avail.slice();
          work = avail.slice();
          reqInfo.revoked = true;
          add({
            phase: '撤销试分配', result: 'unsafe',
            desc: '撤销完成：Available 恢复为 ' + fmt(avail) + '，Allocation 与 Need 恢复原值。请求被拒绝，系统仍保持在原来的安全状态。'
          });
        }
        break;
      }
      var before = work.slice();
      for (var k = 0; k < 3; k++) work[k] += alloc[found][k];
      finish[found] = true;
      seq.push(found);
      round++;
      add({
        phase: '推进', check: found, granted: found, cmp: [true, true, true],
        expr: 'Work = ' + fmt(before) + ' + ' + fmt(alloc[found]) + ' = ' + fmt(work),
        desc: 'P' + found + ' 的 Need ≤ Work，可获得全部所需资源并执行完成；它释放已占资源后 Work = ' + fmt(work) + '。把 P' + found + ' 加入安全序列。'
      });
      if (seq.length === 5) {
        add({
          phase: '结果', result: 'safe',
          desc: '已找到安全序列 ' + names(seq) + '：按此顺序每个进程都能顺利完成，系统处于安全状态。' + (sc.req ? '因此批准 P' + sc.req.p + ' 的请求，试分配转为正式分配。' : '切换上方情形，继续观察资源请求如何改变安全性。')
        });
      }
    }
    return out;
  }

  function render() {
    if (!steps.length) return;
    var s = steps[idx];
    el.avail.textContent = s.avail.join(' ');
    el.work.textContent = s.work.join(' ');
    el.workBox.classList.toggle('flash', s.phase === '推进' || s.phase === '试分配');
    el.round.textContent = s.round;
    el.phase.textContent = SC[scenario].label + ' · ' + s.phase;
    el.cur.textContent = idx + 1;
    el.total.textContent = steps.length;
    el.desc.textContent = s.desc;

    el.rows.innerHTML = s.max.map(function (row, i) {
      var cls = '';
      if (s.granted === i) cls = 'bk-granted';
      else if (s.check === i && s.phase === '安全性算法') cls = 'bk-check';
      var cells = '';
      for (var j = 0; j < 3; j++) {
        var flash = s.flashRow === i ? ' bk-flash' : '';
        cells += '<td>' + s.max[i][j] + '</td>';
        cells += '<td class="' + flash.trim() + '">' + s.alloc[i][j] + '</td>';
        var nc = flash;
        if (s.check === i && s.cmp) nc = s.cmp[j] ? 'bk-ok' : 'bk-bad';
        cells += '<td class="' + nc.trim() + '">' + s.need[i][j] + '</td>';
      }
      var status = s.granted === i ? '已加入序列' : (s.check === i && s.phase === '安全性算法' ? '检查中' : (s.finish[i] ? '已完成' : '—'));
      return '<tr class="' + cls.trim() + '"><td class="bk-name">P' + i + '</td>' + cells +
        '<td>' + (s.finish[i] ? 'true' : 'false') + '</td><td>' + status + '</td></tr>';
    }).join('');

    var seqHtml = s.seq.map(function (i) { return '<span class="bk-chip">P' + i + '</span>'; });
    if (s.result === 'unsafe') seqHtml.push('<span class="bk-chip pending">无</span>');
    else if (s.check !== null && !s.finish[s.check] && s.phase === '安全性算法') seqHtml.push('<span class="bk-chip pending">P' + s.check + ' ?</span>');
    el.seq.innerHTML = seqHtml.length ? seqHtml.join('<span class="bk-arrow">→</span>') : '<span class="bk-chip pending">待求</span>';

    if (!s.reqInfo) {
      el.reqInfo.innerHTML = '当前无资源请求，直接对初始状态执行安全性算法。';
    } else {
      var q = s.reqInfo;
      var info = '<b>请求信息：</b>P' + q.p + ' 发出 Request = ' + fmt(q.v) + '。';
      if (q.okNeed === null) info += ' 等待合法性检查。';
      else if (q.okNeed === false) info += ' <b>Request &gt; Need，非法请求，已拒绝。</b>';
      else if (q.okAvail === null) info += ' Request ≤ Need 合法，等待资源量检查。';
      else if (q.okAvail === false) info += ' <b>Available 不足，P' + q.p + ' 等待。</b>';
      else if (q.revoked) info += ' <b>试分配已撤销，请求被拒绝。</b>';
      else if (q.applied) info += ' <b>试分配已执行，正在检测新状态是否安全。</b>';
      el.reqInfo.innerHTML = info;
    }

    if (s.cmp && s.check !== null && s.phase !== '结果' && s.phase !== '撤销试分配') {
      el.cmp.innerHTML = '<span style="border:none;background:transparent;color:var(--ink-faint)">P' + s.check + ' 逐项比较：</span>' +
        RN.map(function (r, j) {
          return '<span class="' + (s.cmp[j] ? 'ok' : 'bad') + '">' + r + ' 类： Need ' + s.need[s.check][j] + (s.cmp[j] ? ' ≤ ' : ' > ') + ' Work ' + s.work[j] + (s.cmp[j] ? ' ✓' : ' ✗') + '</span>';
        }).join('');
    } else {
      el.cmp.innerHTML = '<span style="border:none;background:transparent;color:var(--ink-faint)">每步会在此列出 Need 与 Work 的逐项比较。</span>';
    }

    if (s.result === 'safe') {
      el.result.className = 'bk-result safe';
      el.result.innerHTML = '✓ 找到安全序列 ' + names(s.seq) + ' —— 系统安全。';
    } else if (s.result === 'unsafe') {
      el.result.className = 'bk-result unsafe';
      el.result.innerHTML = '✗ 找不到安全序列 —— 系统不安全，请求被拒绝。';
    } else {
      el.result.className = 'bk-result idle';
      el.result.textContent = '推导中：已完成 ' + s.seq.length + ' / 5 个进程，当前 Work = ' + fmt(s.work) + '。';
    }

    el.prev.disabled = idx === 0;
    el.next.disabled = idx === steps.length - 1;
  }

  function rebuild() {
    steps = simulate(scenario);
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
      scenario = b.dataset.sc;
      stop(); rebuild();
    });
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

  rebuild();
})();
