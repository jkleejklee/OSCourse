/* ============================================================
   ch5-3 磁盘调度算法 · 交互逻辑（原生 JS，无依赖）
   FCFS / SSTF / SCAN / C-SCAN / LOOK
   请求序列 98 183 37 122 14 124 65 67，初始磁头 53，磁道 0~199
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };

  var REQS = [98, 183, 37, 122, 14, 124, 65, 67];
  var START = 53, LAST = 199;
  var ALGOS = ['fcfs', 'sstf', 'scan', 'cscan', 'look'];
  var META = {
    fcfs:  { name: 'FCFS 先来先服务', grade: '公平；长距离移动多，本例最差' },
    sstf:  { name: 'SSTF 最短寻找时间优先', grade: '局部最优；远处请求可能饥饿' },
    scan:  { name: 'SCAN 电梯算法', grade: '来回扫描，兼顾公平与效率' },
    cscan: { name: 'C-SCAN 单向循环扫描', grade: '只单向服务，响应更均匀' },
    look:  { name: 'LOOK 提前回头', grade: '不必走到端点，比 SCAN 更省' }
  };

  // 生成事件：serve=服务请求；travel=空走到端点或回绕（计入移动距离）
  function eventsFor(algo) {
    var pending = REQS.slice(), head = START, dir = 1, ev = [];
    function serve(t) {
      var d = Math.abs(t - head);
      ev.push({ type: 'serve', t: t, from: head, dist: d });
      head = t;
      pending.splice(pending.indexOf(t), 1);
    }
    function travel(t, note) {
      var d = Math.abs(t - head);
      if (d > 0) ev.push({ type: 'travel', t: t, from: head, dist: d, note: note });
      head = t;
    }
    var asc = function (a, b) { return a - b; }, desc = function (a, b) { return b - a; };

    if (algo === 'fcfs') {
      REQS.slice().forEach(serve);
    } else if (algo === 'sstf') {
      while (pending.length) {
        var best = null, bd = Infinity;
        pending.forEach(function (t) { var d = Math.abs(t - head); if (d < bd || (d === bd && t < best)) { bd = d; best = t; } });
        serve(best);
      }
    } else if (algo === 'scan' || algo === 'cscan') {
      while (pending.length) {
        if (dir === 1) {
          pending.filter(function (t) { return t >= head; }).sort(asc).slice().forEach(serve);
          if (!pending.length) break;
          travel(LAST, '到达磁盘末端 ' + LAST + ' 号磁道，准备反向');
          dir = -1;
          if (algo === 'cscan') { travel(0, '回绕到 0 号磁道（C-SCAN 只在一个方向服务）'); dir = 1; }
        } else {
          pending.filter(function (t) { return t <= head; }).sort(desc).slice().forEach(serve);
          if (!pending.length) break;
          travel(0, '到达磁盘始端 0 号磁道，准备反向');
          dir = 1;
          if (algo === 'cscan') { travel(LAST, '回绕到 ' + LAST + ' 号磁道（C-SCAN 只在一个方向服务）'); dir = -1; }
        }
      }
    } else if (algo === 'look') {
      while (pending.length) {
        if (dir === 1) {
          pending.filter(function (t) { return t >= head; }).sort(asc).slice().forEach(serve);
          if (!pending.length) break;
          dir = -1;
        } else {
          pending.filter(function (t) { return t <= head; }).sort(desc).slice().forEach(serve);
          if (!pending.length) break;
          dir = 1;
        }
      }
    }
    return ev;
  }

  var SUMMARY = {};
  ALGOS.forEach(function (a) {
    var ev = eventsFor(a);
    SUMMARY[a] = {
      total: ev.reduce(function (s, e) { return s + e.dist; }, 0),
      order: ev.filter(function (e) { return e.type === 'serve'; }).map(function (e) { return e.t; })
    };
  });

  function simulate(algo) {
    var ev = eventsFor(algo), steps = [], head = START, total = 0, served = [];
    steps.push({
      head: START, from: null, move: 0, total: 0, served: [], pending: REQS.slice(),
      target: null, type: 'init', dir: '—',
      desc: '初始：磁头位于 ' + START + ' 号磁道，等待服务 ' + REQS.length + ' 个请求：' + REQS.join('、') + '。'
    });
    ev.forEach(function (e) {
      total += e.dist;
      if (e.type === 'serve') {
        served = served.concat([e.t]);
        steps.push({
          head: e.t, from: e.from, move: e.dist, total: total, served: served.slice(),
          pending: REQS.filter(function (t) { return served.indexOf(t) < 0; }),
          target: e.t, type: 'serve',
          dir: e.t > e.from ? '向磁道号增大' : '向磁道号减小',
          desc: '服务请求 ' + e.t + '：磁头从 ' + e.from + ' 移到 ' + e.t + '，移动 ' + e.dist + ' 条磁道；累计移动 ' + total + '。'
        });
      } else {
        steps.push({
          head: e.t, from: e.from, move: e.dist, total: total, served: served.slice(),
          pending: REQS.filter(function (t) { return served.indexOf(t) < 0; }),
          target: null, type: 'travel', dir: e.t > e.from ? '向磁道号增大' : '向磁道号减小',
          desc: e.note + '：磁头从 ' + e.from + ' 移到 ' + e.t + '，移动 ' + e.dist + ' 条磁道；累计移动 ' + total + '。'
        });
      }
      head = e.t;
    });
    return steps;
  }

  var algo = 'fcfs', steps = [], idx = 0, timer = null, speed = 1;

  var el = {
    policy: $('dkPolicy'), head: $('dkHeadVal'), dir: $('dkDirVal'),
    move: $('dkMove'), headMark: $('dkHead'), markers: $('dkMarkers'),
    seq: $('dkSeq'), order: $('dkOrder'),
    metMove: $('metStepMove'), metTotal: $('metTotalMove'), metServed: $('metServed'), metDir: $('metDir'),
    stepDesc: $('stepDesc'), stepCur: $('stepCur'), stepTotal: $('stepTotal'),
    timeCur: $('timeCur'), timeTotal: $('timeTotal'),
    cmpBody: $('dkCmpBody'), bars: $('dkBars'),
    btnReset: $('btnReset'), btnPrev: $('btnPrev'), btnPlay: $('btnPlay'), btnNext: $('btnNext')
  };

  function render() {
    var s = steps[idx];
    el.policy.textContent = META[algo].name;
    el.head.textContent = s.head;
    el.dir.textContent = s.dir;
    el.stepDesc.textContent = s.desc;
    el.stepCur.textContent = idx + 1;
    el.stepTotal.textContent = steps.length;
    el.timeCur.textContent = s.move;
    el.timeTotal.textContent = s.total;

    el.metMove.textContent = s.move;
    el.metTotal.textContent = s.total;
    el.metServed.textContent = s.served.length + ' / ' + REQS.length;
    el.metDir.textContent = s.dir === '—' ? '—' : (s.dir === '向磁道号增大' ? '↑' : '↓');

    // 磁头与移动轨迹
    var hp = s.head / LAST * 100;
    el.headMark.style.left = hp + '%';
    if (s.from !== null) {
      var a = Math.min(s.from, s.head) / LAST * 100;
      var b = Math.abs(s.head - s.from) / LAST * 100;
      el.move.style.display = 'block';
      el.move.style.left = a + '%';
      el.move.style.width = b + '%';
    } else { el.move.style.display = 'none'; }

    // 请求标记（已服务=绿，当前目标=红，未服务=黄）
    el.markers.innerHTML = REQS.map(function (t, i) {
      var done = s.served.indexOf(t) >= 0;
      var isTarget = s.target === t;
      var cls = 'dk-mark' + (done ? ' done' : '') + (isTarget ? ' target' : '');
      var left = t / LAST * 100;
      return '<div class="' + cls + '" style="left:' + left + '%">' +
        '<span class="dm-label' + (i % 2 ? ' low' : '') + '">' + t + '</span>' +
        '<span class="dm-dot"></span></div>';
    }).join('');

    // 请求序列 chips
    el.seq.innerHTML = REQS.map(function (t) {
      var done = s.served.indexOf(t) >= 0;
      return '<span class="dk-chip' + (done ? ' done' : '') + (s.target === t ? ' target' : '') + '">' + t + '</span>';
    }).join('');

    // 已服务次序
    el.order.innerHTML = s.served.length
      ? s.served.map(function (t, i) { return '<span class="dk-order-item">' + (i + 1) + '. ' + t + '</span>'; }).join('')
      : '<span class="dk-order-empty">尚未服务任何请求</span>';

    // 对比表与条形图
    var minTotal = Math.min.apply(null, ALGOS.map(function (a) { return SUMMARY[a].total; }));
    el.cmpBody.innerHTML = ALGOS.map(function (a) {
      var m = SUMMARY[a];
      return '<tr class="' + (a === algo ? 'cur' : '') + '">' +
        '<td><strong>' + META[a].name + '</strong></td>' +
        '<td><code>' + m.order.join(' → ') + '</code></td>' +
        '<td><b>' + m.total + '</b>' + (m.total === minTotal ? ' <span class="tag-best">最少</span>' : '') + '</td>' +
        '<td>' + META[a].grade + '</td></tr>';
    }).join('');
    el.bars.innerHTML = ALGOS.map(function (a) {
      var m = SUMMARY[a], w = m.total / 640 * 100;
      return '<div class="dk-bar-row"><span class="dk-bar-name">' + a.toUpperCase() + '</span>' +
        '<span class="dk-bar-track"><span class="dk-bar-fill' + (a === algo ? ' on' : '') + '" style="width:' + w + '%"></span></span>' +
        '<span class="dk-bar-val">' + m.total + '</span></div>';
    }).join('');

    el.btnPrev.disabled = idx === 0;
    el.btnNext.disabled = idx === steps.length - 1;
  }

  function rebuild() { steps = simulate(algo); idx = 0; render(); }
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

  document.querySelectorAll('.algo-tab').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('.algo-tab').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      algo = b.dataset.algo;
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
