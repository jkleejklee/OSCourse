/* ============================================================
   ch5-2 SPOOLing 假脱机打印 · 交互逻辑（原生 JS，无依赖）
   多进程打印请求 → 输出井排队 → 输出进程依次送打印机
   支持单缓冲 / 双缓冲切换
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };

  var JOBS = [{ id: 'P1', blocks: 2 }, { id: 'P2', blocks: 1 }, { id: 'P3', blocks: 2 }];
  var blank = function () { return { job: null, total: 0, block: 0 }; };

  function simulate(dbl) {
    var procs = JOBS.map(function (j) { return { id: j.id, blocks: j.blocks, submit: false, spooled: false, done: false, state: '就绪（待提交）' }; });
    var buffers = dbl ? [blank(), blank()] : [blank()];
    var well = [], printer = { job: null, block: 0, total: 0, busy: false }, snaps = [];

    function find(id) { return procs.filter(function (p) { return p.id === id; })[0]; }
    function snap(desc, phase, active) {
      snaps.push({
        desc: desc, phase: phase, active: active || [],
        procs: procs.map(function (p) { return { id: p.id, blocks: p.blocks, submit: p.submit, spooled: p.spooled, done: p.done, state: p.state }; }),
        buffers: buffers.map(function (b) { return { job: b.job, total: b.total, block: b.block }; }),
        well: well.map(function (w) { return { job: w.job, blocks: w.blocks }; }),
        printer: { job: printer.job, block: printer.block, total: printer.total, busy: printer.busy },
        doneCount: procs.filter(function (p) { return p.done; }).length
      });
    }

    snap('初始：三个用户进程各有一个打印作业；打印机空闲，磁盘输出井为空。', '初始', []);

    // ---- 提交阶段：每个进程把作业假脱机写入输出井 ----
    procs.forEach(function (p) {
      buffers[0] = { job: p.id, total: p.blocks, block: p.blocks };
      p.submit = true; p.state = '阻塞：等待假脱机';
      snap(p.id + ' 调用打印：输出进程把 ' + p.blocks + ' 块数据写入内存输出缓冲区，' + p.id + ' 暂时阻塞。', '提交请求', ['outbuf', 'outproc']);

      well.push({ job: p.id, blocks: p.blocks });
      buffers[0] = blank();
      p.spooled = true; p.state = '继续执行其他计算';
      snap('输出进程把缓冲区内容写入磁盘输出井排队；' + p.id + ' 被唤醒，以为“已打印完”，继续执行自己的计算。', '假脱机入井', ['outproc', 'outwell']);
    });

    // ---- 打印阶段：输出进程按 FIFO 从输出井取作业送打印机 ----
    while (well.length) {
      var w = well.shift(), p = find(w.job);
      if (dbl && buffers[1].job === w.job) { buffers[0] = buffers[1]; buffers[1] = blank(); }
      else buffers[0] = { job: w.job, total: w.blocks, block: w.blocks };
      printer = { job: w.job, block: 0, total: w.blocks, busy: true };
      snap('输出进程从输出井取出队首 ' + w.job + '，经输出缓冲区送打印机；打印机开始打印。', '取作业送打印', ['outproc', 'outwell', 'outbuf']);

      if (dbl && well.length) {
        var nx = well[0];
        buffers[1] = { job: nx.job, total: nx.blocks, block: nx.blocks };
        snap('双缓冲重叠：打印机正从缓冲区打印 ' + w.job + '，输出进程同时把下一条 ' + nx.job + ' 预装入第二个缓冲区，二者并行。', '双缓冲重叠', ['outproc', 'outbuf', 'printer']);
      }

      for (var b = 1; b <= w.blocks; b++) {
        printer.block = b;
        if (buffers[0].job) buffers[0].block = w.blocks - b;
        snap('打印机正在打印 ' + w.job + ' 的第 ' + b + ' 块（共 ' + w.blocks + ' 块）。', '打印', ['printer']);
      }

      buffers[0] = blank();
      if (dbl) buffers[1] = blank();
      p.done = true;
      printer = { job: null, block: 0, total: 0, busy: false };
      snap(w.job + ' 打印完成，打印机空闲；输出进程接着处理下一条请求。', '打印完成', ['printer', 'outproc']);
    }

    snap('全部完成：3 个进程共享同一台物理打印机，每个进程都觉得自己拥有独立打印机——独占设备变成了共享的虚拟设备。', '全部完成', []);
    return snaps;
  }

  var dbl = false, steps = [], idx = 0, timer = null, speed = 1;

  var el = {
    policy: $('spPolicy'), bufMode: $('spBufMode'), phase: $('spPhase'),
    comps: {
      inproc: $('spCompInProc'), inwell: $('spCompInWell'), outbuf: $('spCompOutBuf'),
      outproc: $('spCompOutProc'), outwell: $('spCompOutWell'), printer: $('spCompPrinter')
    },
    procs: $('spProcs'), buffers: $('spBuffers'), well: $('spWell'),
    printerBox: $('spPrinterBox'),
    stepDesc: $('stepDesc'), stepCur: $('stepCur'), stepTotal: $('stepTotal'),
    timeCur: $('timeCur'), timeTotal: $('timeTotal'),
    statBody: $('spStatBody'), done: $('spDone'),
    btnReset: $('btnReset'), btnPrev: $('btnPrev'), btnPlay: $('btnPlay'), btnNext: $('btnNext')
  };

  function render() {
    var s = steps[idx];
    el.policy.textContent = '假脱机打印 · ' + (dbl ? '双缓冲' : '单缓冲');
    el.bufMode.textContent = dbl ? '输出缓冲区 × 2' : '输出缓冲区 × 1';
    el.phase.textContent = '阶段：' + s.phase;

    // 系统部件高亮
    Object.keys(el.comps).forEach(function (k) {
      el.comps[k].className = 'sp-comp' + (s.active.indexOf(k) >= 0 ? ' active' : '');
    });

    // 用户进程卡片
    el.procs.innerHTML = s.procs.map(function (p) {
      var cls = p.done ? ' done' : (p.submit && !p.spooled ? ' waiting' : '');
      var pct = p.done ? 100 : (p.spooled ? 0 : 0);
      return '<div class="sp-proc' + cls + '">' +
        '<div class="sp-top"><span class="sp-badge">' + p.id + '</span><span class="sp-st">' + p.state + '</span></div>' +
        '<div class="sp-line">打印作业 <b>' + p.blocks + '</b> 块' +
        (p.spooled ? '　<span class="tag ok">已入输出井</span>' : (p.submit ? '　<span class="tag warn">假脱机中</span>' : '')) +
        (p.done ? '　<span class="tag ok">已打印</span>' : '') + '</div>' +
        '<div class="sp-bar"><div class="sp-bar-in" style="width:' + pct + '%"></div></div></div>';
    }).join('');

    // 内存输出缓冲区
    el.buffers.innerHTML = s.buffers.map(function (b, i) {
      var used = !!b.job;
      return '<div class="sp-buf' + (used ? ' used' : '') + '">' +
        '<div class="btitle">输出缓冲区 ' + (s.buffers.length > 1 ? (i + 1) : '') + '</div>' +
        (used
          ? '<div class="bjob"><span class="sp-badge sm">' + b.job + '</span><span>' + b.block + ' / ' + b.total + ' 块</span></div>'
          : '<div class="bempty">空</div>') +
        '</div>';
    }).join('');

    // 磁盘输出井（FIFO 队列）
    el.well.innerHTML = s.well.length
      ? s.well.map(function (w, i) {
          return '<div class="well-item"><span class="wq">#' + (i + 1) + '</span><span class="sp-badge sm">' + w.job + '</span><span>' + w.blocks + ' 块</span></div>';
        }).join('')
      : '<div class="well-empty">输出井为空</div>';

    // 打印机
    if (s.printer.busy) {
      var pct = Math.round(s.printer.block / s.printer.total * 100);
      el.printerBox.className = 'printer-box busy';
      el.printerBox.innerHTML = '<div class="printer-icon">▤</div>' +
        '<div class="printer-info"><div class="pj"><span class="sp-badge sm">' + s.printer.job + '</span> 正在打印 ' + s.printer.block + ' / ' + s.printer.total + ' 块</div>' +
        '<div class="printer-bar"><div class="printer-bar-in" style="width:' + pct + '%"></div></div></div>';
    } else {
      el.printerBox.className = 'printer-box';
      el.printerBox.innerHTML = '<div class="printer-icon">▤</div><div class="printer-info"><div class="pj">打印机空闲</div><div class="printer-bar"><div class="printer-bar-in" style="width:0%"></div></div></div>';
    }

    // 说明与计数
    el.stepDesc.textContent = s.desc;
    el.stepCur.textContent = idx + 1;
    el.stepTotal.textContent = steps.length;
    el.timeCur.textContent = s.doneCount;
    el.timeTotal.textContent = JOBS.length;
    el.done.textContent = s.doneCount;

    // 统计表
    el.statBody.innerHTML = s.procs.map(function (p) {
      return '<tr><td><strong>' + p.id + '</strong></td><td>' + p.blocks + '</td>' +
        '<td>' + (p.submit ? '已提交' : '未提交') + '</td>' +
        '<td>' + (p.spooled ? '已入井' : '—') + '</td>' +
        '<td>' + (p.done ? '已完成' : '—') + '</td>' +
        '<td>' + p.state + '</td></tr>';
    }).join('');

    el.btnPrev.disabled = idx === 0;
    el.btnNext.disabled = idx === steps.length - 1;
  }

  function rebuild() { steps = simulate(dbl); idx = 0; render(); }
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

  document.querySelectorAll('.buf-tab').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('.buf-tab').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      dbl = (b.dataset.buf === 'double');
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
