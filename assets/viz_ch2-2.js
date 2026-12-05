/* ============================================================
   进程调度可视化演示 · 交互逻辑（原生 JS，无依赖）
   算法：FCFS / SJF(非抢占) / Round Robin
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel');
  if (!root) return;

  // 固定输入
  var PROCS = [
    { id: 'P1', arrive: 0, burst: 5, color: '#5B8FF9' },
    { id: 'P2', arrive: 1, burst: 3, color: '#5AD8A6' },
    { id: 'P3', arrive: 2, burst: 1, color: '#F6BD16' },
    { id: 'P4', arrive: 3, burst: 2, color: '#9270CA' }
  ];
  var ALGO_NAME = { fcfs: 'First-Come First-Served', sjf: 'Shortest Job First (non-preemptive)', rr: 'Round Robin' };
  var ALGO_LABEL = { fcfs: 'FCFS', sjf: 'SJF', rr: 'Round Robin' };
  var CODE = {
    fcfs: 'def fcfs(procs):\n    ready, t, done = [], 0, []\n    while len(done) < len(procs):\n        admit_arrivals(ready, t)\n        if not ready:\n            t = next_arrival(); continue\n        p = ready.pop(0)          # 取队首\n        run(p, p.remaining)       # 运行到完成，非抢占\n        t += p.remaining\n        p.remaining = 0\n        done.append(p)',
    sjf: 'def sjf(procs):\n    ready, t, done = [], 0, []\n    while len(done) < len(procs):\n        admit_arrivals(ready, t)\n        if not ready:\n            t = next_arrival(); continue\n        # 选已就绪中 burst 最短者（并列取先到）\n        p = min(ready, key=lambda x:(x.remaining, x.arrive))\n        ready.remove(p)\n        run(p, p.remaining)       # 非抢占\n        t += p.remaining\n        done.append(p)',
    rr: 'def round_robin(procs, q):\n    ready, t, done = [], 0, []\n    while len(done) < len(procs):\n        admit_arrivals(ready, t)\n        if not ready:\n            t = next_arrival(); continue\n        p = ready.pop(0)\n        run(p, min(q, p.remaining))   # 最多一个时间片\n        t += min(q, p.remaining)\n        p.remaining -= q\n        if p.remaining > 0:\n            admit_arrivals(ready, t)  # 新到者先入队\n            ready.append(p)           # 被抢占者随后入队\n        else:\n            done.append(p)'
  };

  var algo = 'fcfs', quantum = 2, steps = [], idx = 0, timer = null, speed = 1;

  // ---------- DOM 缓存 ----------
  var $ = function (id) { return document.getElementById(id); };
  var el = {
    quantumCtrl: $('quantumCtrl'), quantum: $('quantum'), quantumVal: $('quantumVal'),
    policyName: $('policyName'), clock: $('clock'),
    procCards: $('procCards'), readyQueue: $('readyQueue'), cpuBox: $('cpuBox'),
    sliceWrap: $('sliceWrap'), sliceFill: $('sliceFill'),
    gantt: $('gantt'), ganttAxis: $('ganttAxis'),
    stepCur: $('stepCur'), stepTotal: $('stepTotal'), timeCur: $('timeCur'), timeTotal: $('timeTotal'),
    stepDesc: $('stepDesc'), statBody: $('statBody'), statFoot: $('statFoot'),
    btnReset: $('btnReset'), btnPrev: $('btnPrev'), btnPlay: $('btnPlay'), btnNext: $('btnNext'),
    code: $('algoCode'), codeAlgoName: $('codeAlgoName')
  };

  // ---------- 调度模拟：生成每一步快照 ----------
  function simulate(mode, q) {
    var ps = PROCS.map(function (p) { return { id: p.id, arrive: p.arrive, burst: p.burst, color: p.color, rem: p.burst, finish: null, wait: 0 }; });
    var t = 0, ready = [], running = null, segs = [], curSeg = null, snap = [], sliceUsed = 0;
    var guard = 0;

    function admit() {
      ps.forEach(function (p) {
        if (!p.admitted && p.arrive <= t) { p.admitted = true; ready.push(p); }
      });
    }
    function sortedReady() {
      if (mode === 'sjf') ready.sort(function (a, b) { return a.rem - b.rem || a.arrive - b.arrive; });
    }
    function snapshot(desc) {
      snap.push({
        t: t,
        desc: desc,
        running: running ? running.id : null,
        runningColor: running ? running.color : null,
        ready: ready.map(function (p) { return { id: p.id, color: p.color, rem: p.rem }; }),
        procs: ps.map(function (p) { return { id: p.id, color: p.color, arrive: p.arrive, burst: p.burst, rem: p.rem, wait: p.wait, finish: p.finish }; }),
        segs: segs.map(function (s) { return Object.assign({}, s); }),
        slice: (running && mode === 'rr') ? { used: sliceUsed, total: Math.min(q, running.burst || 1) } : null
      });
    }

    while (ps.some(function (p) { return p.finish === null; }) && guard++ < 200) {
      admit();
      // 选进程
      if (!running) {
        if (ready.length === 0) {
          // 空闲，跳到下一次到达
          var next = Math.min.apply(null, ps.filter(function (p) { return p.finish === null && !p.admitted; }).map(function (p) { return p.arrive; }));
          if (!isFinite(next)) break;
          var gap = next - t;
          for (var g = 0; g < gap; g++) {
            segs.push({ pid: 'idle', start: t, end: t + 1, color: null });
            t++;
            admit();
            snapshot('t=' + t + '：就绪队列为空，CPU 空闲，时钟前进到下一次到达。');
          }
          continue;
        }
        sortedReady();
        running = ready.shift();
        sliceUsed = 0;
        if (mode === 'rr') { curSeg = { pid: running.id, start: t, end: t + Math.min(q, running.rem), color: running.color }; segs.push(curSeg); }
        else { curSeg = { pid: running.id, start: t, end: null, color: running.color }; segs.push(curSeg); }
        snapshot('t=' + t + '：调度 ' + running.id + ' 占用 CPU' + (mode === 'rr' ? '（时间片 ' + q + '）' : '，运行至完成') + '。');
      }

      // 等待者等待时间 +1（就绪队列中）
      ready.forEach(function (p) { p.wait += 1; });

      // 执行一个时间单位
      var runAmt = 1;
      running.rem -= runAmt;
      sliceUsed += 1;
      t += 1;

      // 判断完成 / 抢占
      var finished = running.rem <= 0;
      var preempt = (!finished && mode === 'rr' && sliceUsed >= q);
      if (curSeg) curSeg.end = t;

      if (finished) {
        running.finish = t;
        snapshot('t=' + t + '：' + running.id + ' 运行完成，周转 ' + (t - running.arrive) + '，等待 ' + running.wait + '。');
        running = null; curSeg = null;
      } else if (preempt) {
        admit(); // 新到达者先入队
        ready.push(running); // 被抢占者随后入队
        snapshot('t=' + t + '：' + (ready[ready.length - 1].id) + ' 时间片用完，被抢占并排回队尾。');
        running = null; curSeg = null;
      } else {
        snapshot('t=' + t + '：' + running.id + ' 继续执行（剩余 ' + running.rem + '）。');
      }
    }
    // 末尾再补一帧稳定态
    snapshot('全部进程完成。可切换算法或拖动时间片再次观察。');
    return snap;
  }

  // ---------- 渲染 ----------
  function render() {
    if (!steps.length) return;
    var s = steps[idx];
    el.clock.textContent = s.t;
    el.stepCur.textContent = idx + 1;
    el.stepTotal.textContent = steps.length;
    el.timeCur.textContent = s.t;
    el.timeTotal.textContent = steps[steps.length - 1].t;
    el.stepDesc.textContent = s.desc;

    // 进程卡片
    var doneIds = {};
    s.procs.forEach(function (p) { if (p.finish !== null) doneIds[p.id] = 1; });
    el.procCards.innerHTML = s.procs.map(function (p) {
      var donePct = (p.burst - p.rem) / p.burst * 100;
      var running = s.running === p.id;
      return '<div class="pc' + (running ? ' running' : '') + (doneIds[p.id] ? ' done' : '') + '">' +
        '<div class="pc-badge" style="background:' + p.color + '">' + p.id + '</div>' +
        '<div class="pc-info"><div class="pc-top"><span>arrive <b>' + p.arrive + '</b> · burst <b>' + p.burst + '</b></span>' +
        '<span>剩余 <b>' + p.rem + '</b></span></div>' +
        '<div class="pc-bar"><div class="pc-bar-seg pc-bar-done" style="width:' + donePct + '%"></div>' +
        '<div class="pc-bar-seg pc-bar-remain" style="width:' + (100 - donePct) + '%"></div></div></div>' +
        '<div class="pc-wait">等 <b>' + p.wait + '</b></div></div>';
    }).join('');

    // 就绪队列
    el.readyQueue.innerHTML = s.ready.length
      ? s.ready.map(function (p) { return '<div class="rq-item"><span class="dot" style="background:' + p.color + '"></span>' + p.id + ' <span style="margin-left:auto;color:var(--ink-faint)">余 ' + p.rem + '</span></div>'; }).join('')
      : '<span class="empty-hint">空</span>';

    // CPU
    if (s.running) {
      el.cpuBox.className = 'cpu-box busy';
      el.cpuBox.innerHTML = '<div class="cpu-run"><div class="cb-badge" style="background:' + s.runningColor + '">' + s.running + '</div><div class="cb-label">正在运行</div></div>';
    } else {
      el.cpuBox.className = 'cpu-box';
      el.cpuBox.innerHTML = '<span class="cpu-idle">Idle</span>';
    }
    if (s.slice) {
      el.sliceWrap.hidden = false;
      el.sliceFill.style.width = (s.slice.used / s.slice.total * 100) + '%';
    } else { el.sliceWrap.hidden = true; }

    // 甘特图（按段宽等比）
    var maxT = steps[steps.length - 1].t || 1;
    var segs = s.segs;
    el.gantt.innerHTML = segs.map(function (g) {
      var w = (g.end - g.start) / maxT * 100;
      if (g.pid === 'idle') return '<div class="gseg idle" style="width:' + w + '%" title="idle [' + g.start + ',' + g.end + ']">idle</div>';
      return '<div class="gseg" style="width:' + w + '%;background:' + g.color + '" title="' + g.pid + ' [' + g.start + ',' + g.end + ']">' + g.pid + '</div>';
    }).join('');
    var ticks = [];
    for (var k = 0; k <= maxT; k++) ticks.push('<div class="gatick" style="width:' + (100 / (maxT || 1)) + '%">' + k + '</div>');
    el.ganttAxis.innerHTML = ticks.join('');

    // 统计表
    el.statBody.innerHTML = s.procs.map(function (p) {
      var turn = p.finish !== null ? p.finish - p.arrive : '—';
      return '<tr><td><span class="pdot" style="background:' + p.color + '"></span>' + p.id + '</td><td>' + p.arrive + '</td><td>' + p.burst + '</td><td>' + (p.finish === null ? '—' : p.finish) + '</td><td>' + turn + '</td><td>' + p.wait + '</td></tr>';
    }).join('');
    var finished = s.procs.filter(function (p) { return p.finish !== null; });
    if (finished.length === s.procs.length) {
      var avgW = finished.reduce(function (a, p) { return a + p.wait; }, 0) / finished.length;
      var avgT = finished.reduce(function (a, p) { return a + (p.finish - p.arrive); }, 0) / finished.length;
      el.statFoot.innerHTML = '<tr><td colspan="5">平均（' + algo.toUpperCase() + '）</td><td>' + avgW.toFixed(2) + ' / 周转 ' + avgT.toFixed(2) + '</td></tr>';
    } else {
      el.statFoot.innerHTML = '';
    }

    el.btnPrev.disabled = idx === 0;
    el.btnNext.disabled = idx === steps.length - 1;
  }

  function rebuild() {
    steps = simulate(algo, quantum);
    idx = 0;
    el.policyName.textContent = 'Policy: ' + ALGO_NAME[algo];
    el.codeAlgoName.textContent = ALGO_LABEL[algo];
    el.code.textContent = CODE[algo];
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
      algo = b.dataset.algo;
      el.quantumCtrl.hidden = algo !== 'rr';
      stop(); rebuild();
    });
  });
  el.quantum.addEventListener('input', function () {
    quantum = parseInt(this.value, 10);
    el.quantumVal.textContent = quantum;
    stop(); rebuild();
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
