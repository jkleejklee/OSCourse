/* ============================================================
   进程五状态转换 · 交互式演示（原生 JS，无依赖）
   创建 → 就绪 → 运行 → 阻塞 → 唤醒回就绪 → 终止
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };
  var el = {
    cpu: $('b21Cpu'), trans: $('b21Trans'),
    cols: [$('b21C0'), $('b21C1'), $('b21C2'), $('b21C3'), $('b21C4')],
    wrapCols: [$('b21ColNew'), $('b21ColReady'), $('b21ColRun'), $('b21ColBlock'), $('b21ColExit')],
    counts: $('b21Counts'),
    stepCur: $('b21StepCur'), stepTotal: $('b21StepTotal'),
    reset: $('b21Reset'), prev: $('b21Prev'), play: $('b21Play'), next: $('b21Next'),
    desc: $('b21Desc'), statBody: $('b21StatBody')
  };
  if (!el.cols[0] || !el.desc) return;

  var PROCS = [
    { id: 'P1', color: '#5B8FF9' },
    { id: 'P2', color: '#5AD8A6' },
    { id: 'P3', color: '#F6BD16' }
  ];
  var STATE_NAME = { none: '未创建', new: '创建态', ready: '就绪态', run: '执行态', blocked: '阻塞态', exit: '终止态' };
  var STATE_KEY = ['new', 'ready', 'run', 'blocked', 'exit'];
  var TRANS = {
    create: '无 → 创建态', admit: '创建态 → 就绪态', dispatch: '就绪态 → 执行态',
    run: '执行态（正在运行）', io: '执行态 → 阻塞态', slice: '执行态 → 就绪态',
    ioDone: '阻塞态 → 就绪态', exit: '执行态 → 终止态', end: '全部进程已终止'
  };

  // 事件脚本：每步推进一次状态迁移
  var SCRIPT = [
    { ev: 'create', pid: 'P1', desc: '新进程 P1 被创建：系统为其分配 PCB，写入标识符、程序计数器、寄存器现场、优先级与地址空间等信息，此时处于创建态，尚未进入就绪队列。' },
    { ev: 'admit', pid: 'P1', desc: 'P1 创建完成并获得内存资源，作业调度将其调入内存、插入就绪队列，状态由创建态转为就绪态，等待被 CPU 调度。' },
    { ev: 'dispatch', pid: 'P1', desc: 'CPU 空闲，调度程序从就绪队列选中 P1，为其分配时间片并装入进程现场，P1 进入执行态占用 CPU。' },
    { ev: 'run', pid: 'P1', desc: 'P1 正在 CPU 上运行，程序计数器不断推进，占用 CPU 时间增加。' },
    { ev: 'io', pid: 'P1', desc: 'P1 执行中请求磁盘 I/O。由于要等待 I/O 完成而无法继续运行，它主动进入阻塞态并让出 CPU；阻塞是进程自身的主动行为。' },
    { ev: 'create', pid: 'P2', desc: 'P2 被创建：分配新的 PCB 并初始化各项字段，进入创建态。' },
    { ev: 'admit', pid: 'P2', desc: 'P2 创建完成，进入就绪队列排队，等待调度。' },
    { ev: 'dispatch', pid: 'P2', desc: 'CPU 因 P1 阻塞而空闲，调度程序选中 P2，P2 由就绪态转为执行态。' },
    { ev: 'slice', pid: 'P2', desc: 'P2 的时间片用完，被剥夺 CPU，被动回到就绪队列末尾，等待下一轮调度。这是"执行态 → 就绪态"的转换，不是阻塞。' },
    { ev: 'create', pid: 'P3', desc: 'P3 被创建并分配 PCB，进入创建态。' },
    { ev: 'admit', pid: 'P3', desc: 'P3 创建完成，加入就绪队列，此时就绪队列中有 P2 与 P3。' },
    { ev: 'dispatch', pid: 'P3', desc: '调度程序选中 P3，P3 获得 CPU 进入执行态。' },
    { ev: 'exit', pid: 'P3', desc: 'P3 运行结束，正常退出：释放代码、数据、堆栈及打开文件等资源，回收 PCB，进入终止态。' },
    { ev: 'dispatch', pid: 'P2', desc: 'CPU 再次空闲，调度 P2 继续执行，P2 由就绪态回到执行态。' },
    { ev: 'ioDone', pid: 'P1', desc: 'P1 等待的 I/O 完成，设备中断处理程序将其唤醒。P1 从阻塞态转为就绪态，重新排入就绪队列，不能直接回到执行态。' },
    { ev: 'exit', pid: 'P2', desc: 'P2 运行结束，释放资源并回收 PCB，进入终止态；CPU 再次空闲。' },
    { ev: 'dispatch', pid: 'P1', desc: '调度程序选中已被唤醒的 P1，P1 由就绪态进入执行态，继续从上次中断的断点运行。' },
    { ev: 'exit', pid: 'P1', desc: 'P1 运行结束，回收 PCB 与全部资源，进入终止态。三个进程生命周期全部完成。' },
    { ev: 'end', pid: null, desc: '演示结束。请特别记住两条非法转换：阻塞态不能直接到执行态；就绪态也不能直接进入阻塞态（只有运行中的进程才会因等待事件而阻塞）。' }
  ];

  var steps = [], idx = 0, timer = null, speed = 1;

  function simulate() {
    var states = {}, info = {}, cpu = null, out = [];
    PROCS.forEach(function (p) {
      states[p.id] = 'none';
      info[p.id] = { cpu: 0, wait: '无', note: '尚未创建' };
    });
    SCRIPT.forEach(function (a) {
      var pid = a.pid;
      if (pid) {
        var i = info[pid];
        if (a.ev === 'create') { states[pid] = 'new'; i.note = '已分配 PCB，等待调入内存'; }
        else if (a.ev === 'admit') { states[pid] = 'ready'; i.note = '在就绪队列中等待调度'; }
        else if (a.ev === 'dispatch') { states[pid] = 'run'; cpu = pid; i.cpu++; i.note = '刚获得 CPU，装入现场'; }
        else if (a.ev === 'run') { i.cpu++; i.note = '正在占用 CPU 执行'; }
        else if (a.ev === 'io') { states[pid] = 'blocked'; cpu = null; i.wait = '等待磁盘 I/O'; i.note = '主动阻塞，让出 CPU'; }
        else if (a.ev === 'slice') { states[pid] = 'ready'; cpu = null; i.note = '时间片用完，回到队尾'; }
        else if (a.ev === 'ioDone') { states[pid] = 'ready'; i.wait = '已完成'; i.note = '被中断唤醒，重新排队'; }
        else if (a.ev === 'exit') { states[pid] = 'exit'; cpu = null; i.note = '已终止，PCB 被回收'; }
      }
      var snapStates = Object.assign({}, states);
      var snapInfo = {};
      PROCS.forEach(function (p) { snapInfo[p.id] = Object.assign({}, info[p.id]); });
      var counts = {};
      STATE_KEY.forEach(function (k) { counts[k] = 0; });
      PROCS.forEach(function (p) { if (snapStates[p.id] !== 'none') counts[snapStates[p.id]]++; });
      out.push({
        ev: a.ev, pid: pid, desc: a.desc, trans: TRANS[a.ev], cpu: cpu,
        states: snapStates, info: snapInfo, counts: counts
      });
    });
    return out;
  }

  function render() {
    if (!steps.length) return;
    var s = steps[idx];
    el.stepCur.textContent = idx + 1;
    el.stepTotal.textContent = steps.length;
    el.desc.textContent = s.desc;
    el.trans.textContent = '本次转换：' + s.trans + (s.pid ? '（' + s.pid + '）' : '');

    if (s.cpu) {
      var cp = PROCS.filter(function (p) { return p.id === s.cpu; })[0];
      el.cpu.className = '';
      el.cpu.innerHTML = '<span class="badge" style="background:' + cp.color + '">' + cp.id + '</span> 正在运行（已装入现场，占用 CPU）';
    } else {
      el.cpu.className = 'idle';
      el.cpu.textContent = '空闲（没有进程占用 CPU）';
    }

    var highlightState = s.pid ? s.states[s.pid] : null;
    STATE_KEY.forEach(function (key, ci) {
      el.wrapCols[ci].classList.toggle('hot', !!s.pid && highlightState === key);
      var cards = PROCS.filter(function (p) { return s.states[p.id] === key; });
      el.cols[ci].innerHTML = cards.length ? cards.map(function (p) {
        var now = p.id === s.pid;
        var inf = s.info[p.id];
        return '<div class="b21-card' + (now ? ' now' : '') + '">' +
          '<div class="cn2"><span class="dot" style="background:' + p.color + '"></span>' + p.id + '</div>' +
          '<div class="cs">CPU：<b>' + inf.cpu + '</b> 单位<br>等待：<b>' + inf.wait + '</b></div></div>';
      }).join('') : '<span class="empty-hint">空</span>';
    });

    el.counts.innerHTML = STATE_KEY.map(function (k, i) {
      var colors = ['#E8A33D', '#1F5C99', '#3E8E5A', '#C25450', '#7A8699'];
      return '<span><span class="dot" style="display:inline-block;width:9px;height:9px;border-radius:50%;background:' + colors[i] + ';margin-right:5px"></span>' +
        STATE_NAME[k] + ' <b>' + s.counts[k] + '</b></span>';
    }).join('');

    el.statBody.innerHTML = PROCS.map(function (p) {
      var st = s.states[p.id], inf = s.info[p.id];
      if (st === 'none') return '';
      return '<tr><td><span class="pdot" style="background:' + p.color + '"></span>' + p.id + '</td><td>' + STATE_NAME[st] + '</td><td>' +
        inf.cpu + '</td><td>' + inf.wait + '</td><td>' + inf.note + '</td></tr>';
    }).join('') || '<tr><td colspan="5">尚无进程被创建。</td></tr>';

    el.prev.disabled = idx === 0;
    el.next.disabled = idx === steps.length - 1;
  }

  function rebuild() { steps = simulate(); idx = 0; render(); }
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

  root.querySelectorAll('.evt-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      var type = b.getAttribute('data-evt');
      var target = type === 'done' ? 'ioDone' : type;
      var found = -1;
      for (var k = idx + 1; k < steps.length; k++) if (steps[k].ev === target) { found = k; break; }
      if (found < 0) for (var j = 0; j < steps.length; j++) if (steps[j].ev === target) { found = j; break; }
      stop();
      if (found >= 0) { idx = found; render(); }
    });
  });
  el.play.addEventListener('click', play);
  el.prev.addEventListener('click', function () { stop(); if (idx > 0) { idx--; render(); } });
  el.next.addEventListener('click', function () { stop(); if (idx < steps.length - 1) { idx++; render(); } });
  el.reset.addEventListener('click', function () { stop(); idx = 0; render(); });
  root.querySelectorAll('.speed-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.speed-btn').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      speed = parseFloat(b.getAttribute('data-speed'));
      if (timer) { stop(); play(); }
    });
  });

  rebuild();
})();
