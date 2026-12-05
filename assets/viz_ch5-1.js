/* ============================================================
   ch5-1 I/O 控制方式对比 · 交互逻辑（原生 JS，无依赖）
   四种方式：程序查询(轮询) / 中断驱动 / DMA / 通道
   一次数据传输（4 个字）中 CPU 与设备/控制器的交互时间轴
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };

  var MODES = ['poll', 'irq', 'dma', 'ch'];
  var META = {
    poll: { name: '程序查询（轮询）', en: 'Programmed I/O', path: '经过 CPU', intervene: '持续查询 + 8 次 CPU 操作', grade: '效率最低：CPU 全程忙等' },
    irq:  { name: '中断驱动', en: 'Interrupt-driven', path: '经过 CPU', intervene: '1 次启动 + 4 次中断', grade: '设备准备期间 CPU 可并行' },
    dma:  { name: 'DMA 直接存取', en: 'Direct Memory Access', path: '不经过 CPU', intervene: '1 次启动 + 1 次结束中断', grade: '整块传送，CPU 介入很少' },
    ch:   { name: '通道控制', en: 'I/O Channel', path: '不经过 CPU', intervene: '1 次启动 + 1 次结束中断', grade: '通道程序可管多设备，介入最少' }
  };
  var CH = { init: '启', poll: '查', xfer: '传', irq: '中', idle: '闲', done: '完' };

  // 每个时隙一条记录：cpu=CPU状态, comp=当前工作部件, flow=是否数据流动, dev=设备侧是否工作, text=说明
  var TICKS = {
    poll: [
      { cpu: 'init', comp: 'cpu', flow: false, dev: false, text: '① CPU 向设备控制器发读命令，置“启动”位，开始一次 I/O。' },
      { cpu: 'poll', comp: 'device', flow: false, dev: true, text: '② CPU 循环读取状态字：设备尚未就绪，只能忙等，不能做别的工作。' },
      { cpu: 'poll', comp: 'device', flow: false, dev: true, text: '③ 再次查询：设备仍在准备数据，CPU 继续空转等待。' },
      { cpu: 'poll', comp: 'device', flow: false, dev: true, text: '④ 查询到“就绪”位，数据已进入设备数据寄存器。' },
      { cpu: 'xfer', comp: 'cpu', flow: true, dev: false, text: '⑤ CPU 从数据寄存器取走第 1 个字，写入主存。' },
      { cpu: 'xfer', comp: 'cpu', flow: true, dev: false, text: '⑥ CPU 取第 2 个字写入主存。' },
      { cpu: 'xfer', comp: 'cpu', flow: true, dev: false, text: '⑦ CPU 取第 3 个字写入主存。' },
      { cpu: 'xfer', comp: 'cpu', flow: true, dev: false, text: '⑧ CPU 取第 4 个字写入主存。' },
      { cpu: 'done', comp: 'none', flow: false, dev: false, text: '⑨ 块传送完成：全程由 CPU 查询并搬运，CPU 没有空闲时隙，效率最低。' }
    ],
    irq: [
      { cpu: 'init', comp: 'cpu', flow: false, dev: false, text: '① CPU 发读命令并开中断，随后转去执行其他程序。' },
      { cpu: 'idle', comp: 'device', flow: false, dev: true, text: '② 设备准备第 1 个字；CPU 并行执行用户程序（不需忙等）。' },
      { cpu: 'irq', comp: 'cpu', flow: true, dev: false, text: '③ 第 1 字就绪发中断；CPU 响应、取字存主存、返回原程序。' },
      { cpu: 'idle', comp: 'device', flow: false, dev: true, text: '④ CPU 继续其他程序；设备准备第 2 个字。' },
      { cpu: 'irq', comp: 'cpu', flow: true, dev: false, text: '⑤ 中断处理：传送第 2 个字。' },
      { cpu: 'idle', comp: 'device', flow: false, dev: true, text: '⑥ CPU 继续其他程序；设备准备第 3 个字。' },
      { cpu: 'irq', comp: 'cpu', flow: true, dev: false, text: '⑦ 中断处理：传送第 3 个字。' },
      { cpu: 'idle', comp: 'device', flow: false, dev: true, text: '⑧ CPU 继续其他程序；设备准备第 4 个字。' },
      { cpu: 'irq', comp: 'cpu', flow: true, dev: false, text: '⑨ 中断处理：传送第 4 个字。' },
      { cpu: 'done', comp: 'none', flow: false, dev: false, text: '⑩ 完成：设备准备期间 CPU 可另用，但每个字都要中断一次、且都经过 CPU。' }
    ],
    dma: [
      { cpu: 'init', comp: 'cpu', flow: false, dev: false, text: '① CPU 向 DMA 控制器写入主存首址、字数和方向，启动设备。' },
      { cpu: 'idle', comp: 'dma', flow: true, dev: true, text: '② DMA 接管总线，第 1 个字由设备直接写入主存（周期窃取）。' },
      { cpu: 'idle', comp: 'dma', flow: true, dev: true, text: '③ DMA 传第 2 字到主存，CPU 继续执行自己的程序。' },
      { cpu: 'idle', comp: 'dma', flow: true, dev: true, text: '④ DMA 传第 3 字到主存。' },
      { cpu: 'idle', comp: 'dma', flow: true, dev: true, text: '⑤ DMA 传第 4 字到主存。' },
      { cpu: 'irq', comp: 'dma', flow: false, dev: true, text: '⑥ 整块传完，DMA 控制器发中断，CPU 仅做结束处理。' },
      { cpu: 'done', comp: 'none', flow: false, dev: false, text: '⑦ 完成：数据不经过 CPU，CPU 只在开始与结束时介入。' }
    ],
    ch: [
      { cpu: 'init', comp: 'cpu', flow: false, dev: false, text: '① CPU 执行“启动通道”指令，给出通道程序首址与设备号。' },
      { cpu: 'idle', comp: 'ch', flow: true, dev: true, text: '② 通道取出并执行通道程序，控制设备把第 1 字写入主存。' },
      { cpu: 'idle', comp: 'ch', flow: true, dev: true, text: '③ 通道继续执行通道程序，传第 2 字。' },
      { cpu: 'idle', comp: 'ch', flow: true, dev: true, text: '④ 通道传第 3 字。' },
      { cpu: 'idle', comp: 'ch', flow: true, dev: true, text: '⑤ 通道传第 4 字（可执行多块、多台设备的复杂 I/O）。' },
      { cpu: 'irq', comp: 'ch', flow: false, dev: true, text: '⑥ 通道程序执行完毕，向 CPU 发中断报告完成。' },
      { cpu: 'done', comp: 'none', flow: false, dev: false, text: '⑦ 完成：CPU 仅启动与善后，通道是专用处理器，介入最少。' }
    ]
  };

  var mode = 'poll', idx = 0, timer = null, speed = 1;

  var el = {
    policy: $('ioPolicy'), tick: $('ioTick'), hint: $('ioHint'),
    compCpu: $('compCpu'), compDev: $('compDev'), compDma: $('compDma'), compCh: $('compCh'),
    flow: $('ioFlow'), flowNote: $('ioFlowNote'),
    cpuRow: $('ioCpuRow'), devRow: $('ioDevRow'),
    stepDesc: $('stepDesc'), stepCur: $('stepCur'), stepTotal: $('stepTotal'),
    timeCur: $('timeCur'), timeTotal: $('timeTotal'),
    metTick: $('metTick'), metBusy: $('metBusy'), metFree: $('metFree'), metWord: $('metWord'),
    cmpBody: $('cmpBody'),
    btnReset: $('btnReset'), btnPrev: $('btnPrev'), btnPlay: $('btnPlay'), btnNext: $('btnNext')
  };

  function busyOf(m) {
    return TICKS[m].filter(function (t) { return t.cpu === 'init' || t.cpu === 'poll' || t.cpu === 'xfer' || t.cpu === 'irq'; }).length;
  }
  function freeOf(m) { return TICKS[m].filter(function (t) { return t.cpu === 'idle'; }).length; }

  function flowNodes() {
    var through = (mode === 'poll' || mode === 'irq');
    var mid = (mode === 'dma') ? 'DMA控制器' : (mode === 'ch') ? '通道控制器' : '设备控制器';
    return through ? ['外设', mid, '系统总线', 'CPU', '主存'] : ['外设', mid, '系统总线', '主存'];
  }

  function render() {
    var ticks = TICKS[mode], s = ticks[idx];
    el.policy.textContent = META[mode].name + ' · ' + META[mode].en;
    el.tick.textContent = (idx + 1);
    el.hint.textContent = '数据块 = 4 个字　|　数据通路：' + META[mode].path;

    // 部件高亮
    [[el.compCpu, 'cpu'], [el.compDev, 'device'], [el.compDma, 'dma'], [el.compCh, 'ch']].forEach(function (p) {
      p[0].className = 'io-comp' + (s.comp === p[1] ? ' active' : '');
    });

    // 数据通路
    var nodes = flowNodes();
    var hot = s.flow;
    var html = '';
    for (var i = 0; i < nodes.length; i++) {
      html += '<div class="fnode' + (hot ? ' hot' : '') + '">' + nodes[i] + '</div>';
      if (i < nodes.length - 1) html += '<div class="farrow' + (hot ? ' hot' : '') + '">→</div>';
    }
    el.flow.innerHTML = html;
    el.flowNote.textContent = s.flow
      ? (META[mode].path === '经过 CPU'
          ? '此刻数据：设备 → 控制器 → 总线 → CPU 寄存器 → 主存'
          : '此刻数据：设备 → 控制器 → 总线 → 主存（绕开 CPU）')
      : '此刻无数据流动：由 ' + ({ cpu: 'CPU', device: '设备控制器', dma: 'DMA控制器', ch: '通道控制器', none: '系统' }[s.comp]) + ' 执行控制操作';

    // 时间轴（累积到当前时隙，当前格高亮）
    var cpuCells = '', devCells = '';
    for (var k = 0; k < ticks.length; k++) {
      var t = ticks[k];
      cpuCells += '<div class="tl-cell s-' + (k <= idx ? t.cpu : 'future') + (k === idx ? ' cur' : '') + '">' + (k <= idx ? CH[t.cpu] : '') + '</div>';
      devCells += '<div class="tl-cell ' + (k <= idx ? (t.dev ? 's-work' : 's-none') : 's-future') + (k === idx ? ' cur' : '') + '">' + (k <= idx && t.dev ? '工' : '') + '</div>';
    }
    el.cpuRow.innerHTML = cpuCells;
    el.devRow.innerHTML = devCells;

    // 说明与步进信息
    el.stepDesc.textContent = s.text;
    el.stepCur.textContent = idx + 1;
    el.stepTotal.textContent = ticks.length;
    el.timeCur.textContent = idx + 1;
    el.timeTotal.textContent = ticks.length;

    // 累计指标
    var upto = ticks.slice(0, idx + 1);
    var busyN = upto.filter(function (t) { return t.cpu !== 'idle' && t.cpu !== 'done'; }).length;
    var freeN = upto.filter(function (t) { return t.cpu === 'idle'; }).length;
    var wordsN = upto.filter(function (t) { return t.cpu === 'xfer'; }).length;
    el.metTick.textContent = idx + 1;
    el.metBusy.textContent = busyN;
    el.metFree.textContent = freeN;
    el.metWord.textContent = wordsN + ' / 4';

    // 对比表（高亮当前方式）
    el.cmpBody.innerHTML = MODES.map(function (m) {
      return '<tr class="' + (m === mode ? 'cur' : '') + '">' +
        '<td><strong>' + META[m].name + '</strong></td>' +
        '<td>' + META[m].path + '</td>' +
        '<td>' + META[m].intervene + '</td>' +
        '<td>' + busyOf(m) + '</td>' +
        '<td>' + freeOf(m) + '</td>' +
        '<td>' + META[m].grade + '</td></tr>';
    }).join('');

    el.btnPrev.disabled = idx === 0;
    el.btnNext.disabled = idx === ticks.length - 1;
  }

  function rebuild() { idx = 0; render(); }
  function stop() { if (timer) { clearInterval(timer); timer = null; } el.btnPlay.textContent = '▶'; }
  function play() {
    if (timer) { stop(); return; }
    if (idx >= TICKS[mode].length - 1) idx = 0;
    el.btnPlay.textContent = '❚❚';
    timer = setInterval(function () {
      if (idx >= TICKS[mode].length - 1) { stop(); return; }
      idx++; render();
    }, 900 / speed);
  }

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
  el.btnNext.addEventListener('click', function () { stop(); if (idx < TICKS[mode].length - 1) { idx++; render(); } });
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
