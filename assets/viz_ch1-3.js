/* ============================================================
   程序运行环境 · 系统调用与中断处理流程（原生 JS，无依赖）
   场景一：系统调用 read（陷入内核 → 服务 → 阻塞/唤醒 → 返回）
   场景二：时钟中断响应（中断隐指令 → 处理 → 调度 → 返回）
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };
  var clone = function (o) { return JSON.parse(JSON.stringify(o)); };

  var scene = 'syscall', steps = [], idx = 0, timer = null, speed = 1, nodes = [];

  var el = {
    stageTitle: $('stageTitle'), clock: $('clock'),
    modeBox: $('modeBox'), cpuMode: $('cpuMode'), modeSub: $('modeSub'),
    pcVal: $('pcVal'), instrVal: $('instrVal'), pswVal: $('pswVal'), irqVal: $('irqVal'),
    flowTrack: $('flowTrack'), userStack: $('userStack'), kernelStack: $('kernelStack'),
    regNo: $('regNo'), regArg: $('regArg'), regRet: $('regRet'), irqSrc: $('irqSrc'), intBox: $('intBox'),
    stepCur: $('stepCur'), stepTotal: $('stepTotal'), timeCur: $('timeCur'), timeTotal: $('timeTotal'),
    stepDesc: $('stepDesc'), statBody: $('statBody'),
    btnReset: $('btnReset'), btnPrev: $('btnPrev'), btnPlay: $('btnPlay'), btnNext: $('btnNext')
  };

  function initState() {
    return {
      mode: '用户态', kern: false, pc: '0x0800', instr: '—', psw: '用户态', irq: '开中断',
      userStack: [], kernelStack: [], regNo: '—', regArg: '—', regRet: '—', irqSrc: '—',
      intText: '—', desc: ''
    };
  }

  /* 用状态机逐节点推进：每次 apply 改变状态，再生成一份快照 */
  function buildScene(kind) {
    var st = initState(), snaps = [], labels = [];
    function node(label, apply, desc, intText) {
      labels.push(label);
      apply(st);
      var s = clone(st);
      s.label = label; s.active = labels.length - 1; s.desc = desc;
      if (intText) s.intText = intText;
      snaps.push(s);
    }

    if (kind === 'syscall') {
      node('用户程序', function (s) { s.pc = '0x0800'; s.instr = 'CALL read(fd, buf, n)'; },
        '用户程序执行到 read() 调用点。它运行在用户态，不能直接访问磁盘等设备，必须请求操作系统代劳。',
        '系统调用是用户程序主动请求内核服务的唯一正规入口，又称软中断或陷入。');
      node('准备参数', function (s) {
        s.pc = '0x0804'; s.regNo = '3 (read)'; s.regArg = 'fd=3, buf=0x2000, n=128';
        s.instr = 'MOV R0,#3 ; 设置参数';
      }, '把系统调用号 3（read）和参数按约定放入寄存器，为陷入内核做准备。',
        '库函数把调用号放入约定寄存器，再执行一条访管指令。');
      node('trap 陷入', function (s) { s.pc = '0x0806'; s.instr = 'TRAP / 访管指令'; },
        '执行 trap 访管指令，CPU 产生陷入（软中断），从用户态切换到核心态。',
        'trap 由指令主动触发，属于内中断；中断指令执行完后才响应，位置可预期。');
      node('硬件保存现场', function (s) {
        s.mode = '核心态'; s.kern = true; s.psw = '核心态'; s.irq = '关中断';
        s.kernelStack = ['断点 PC=0x0808', 'PSW：用户态/开中断', '通用寄存器 R0~R7'];
        s.instr = '中断隐指令：压栈保护现场';
      }, '中断隐指令自动关中断，并把断点 PC、程序状态字 PSW 和通用寄存器压入内核栈，防止现场被后续中断破坏。',
        '中断隐指令由硬件完成：关中断 → 保存断点与 PSW → 引出中断服务程序入口。');
      node('向量分派', function (s) { s.pc = '0x8000'; s.instr = '系统调用表[3] → sys_read'; },
        '按系统调用号查入口表，转到编号为 3 的 read 服务例程。',
        '系统调用号经系统调用表转换成服务例程入口地址，作用类似中断类型码查中断向量表。');
      node('执行服务例程', function (s) { s.pc = '0x8100'; s.instr = 'sys_read()：校验参数，启动磁盘 I/O'; },
        '内核验证参数合法性并向磁盘控制器发出读命令；此时数据尚未就绪。',
        '服务例程运行在核心态，可以执行特权指令并直接操纵设备控制器。');
      node('阻塞与调度', function (s) {
        s.pc = '0x8200'; s.instr = 'sleep() → schedule()'; s.kernelStack = [];
      }, '调用 read 的进程阻塞：OS 把它在内核栈中的现场保存到 PCB，状态改为阻塞，并调度另一就绪进程上 CPU。',
        '阻塞进程不占用 CPU；其现场保存在 PCB，等数据到达后被唤醒再恢复。');
      node('I/O 完成中断', function (s) {
        s.pc = '0x0090'; s.instr = '磁盘中断处理程序'; s.irqSrc = '磁盘控制器';
        s.kernelStack = ['断点 PC=0x0300', 'PSW：用户态/开中断', '通用寄存器 R0~R7'];
        s.psw = '核心态'; s.irq = '关中断';
      }, '磁盘数据传送完成，控制器发出中断请求。CPU 在执行完当前指令后响应，保存被中断进程的现场，转入磁盘中断处理程序。',
        '外中断由设备异步发出，与 CPU 正在执行的指令无关，属于真正的"随机事件"。');
      node('唤醒原进程', function (s) { s.instr = 'wakeup(原进程) → 就绪'; s.regRet = '数据已就绪'; },
        '中断处理程序检查等待队列，把等待本次磁盘读取的原进程由阻塞态改为就绪态。',
        '唤醒只是把进程置为就绪，是否立即运行取决于调度策略。');
      node('恢复现场', function (s) {
        s.pc = '0x0808'; s.instr = 'IRET：弹出断点与 PSW'; s.kernelStack = []; s.irq = '开中断';
      }, '执行中断返回：从内核栈依次恢复通用寄存器、PSW 与断点 PC，并重新开中断。',
        '恢复现场的顺序与保存时相反，最后开中断，保证恢复过程不被打断。');
      node('返回用户态', function (s) {
        s.mode = '用户态'; s.kern = false; s.psw = '用户态'; s.pc = '0x0808';
        s.regRet = '128 字节'; s.instr = 'read() 返回 128';
      }, 'CPU 回到用户态，从 trap 指令的下一条指令继续执行，read() 拿到返回值。一次系统调用完整结束。',
        '完整路径：用户态 → 核心态（陷入）→ 服务/阻塞/中断 → 核心态返回 → 用户态。');
    } else {
      node('用户程序运行', function (s) { s.pc = '0x1200'; s.instr = 'ADD R1, R2'; s.irqSrc = '—'; },
        '用户程序正在顺序执行指令，CPU 处于用户态、开中断状态。',
        'CPU 只在每条指令执行完后才检测是否有中断请求。');
      node('时钟中断到达', function (s) {
        s.irqSrc = '定时器（时钟）'; s.instr = '本条指令执行完毕，检测到中断请求';
      }, '定时器产生时钟中断请求。CPU 在当前指令执行完后检测到中断，准备响应。',
        '时钟中断是典型外中断：周期到达，用于维护系统时间与进程时间片。');
      node('响应中断', function (s) {
        s.mode = '核心态'; s.kern = true; s.psw = '核心态'; s.irq = '关中断'; s.pc = '0x0080';
        s.instr = '查中断向量表 → 时钟中断入口';
      }, 'CPU 关中断、由中断类型码查向量表得到入口地址，转入时钟中断处理程序。',
        '中断响应由硬件自动完成：关中断、保存断点、查向量表转入处理程序。');
      node('保存现场', function (s) {
        s.kernelStack = ['断点 PC=0x1204', 'PSW：用户态/开中断', '通用寄存器 R0~R7'];
        s.instr = '中断隐指令：压栈保护现场';
      }, '硬件把断点、PSW 与通用寄存器压入内核栈，随后由软件继续保存其余寄存器，保证将来能精确回到断点。',
        '保存现场是中断处理的第一步；若允许嵌套，需由软件再保存被嵌套程序现场。');
      node('中断处理', function (s) { s.pc = '0x00C0'; s.instr = '更新 jiffies；当前进程时间片 -1'; },
        '时钟中断处理程序更新系统时间统计，并把当前进程的时间片计数减一，发现已用完，设置调度标志。',
        '时间片是分时调度的基础；时钟中断是驱动调度器运行的主要动力。');
      node('调度切换', function (s) { s.kernelStack = []; s.instr = 'schedule() → 选中进程 B'; },
        '把被中断进程的现场保存到它的 PCB，状态改为就绪，调度器选中另一个就绪进程 B。',
        '进程切换要保存旧进程现场、装入新进程现场，开销远大于单纯的中断返回。');
      node('恢复新进程现场', function (s) {
        s.pc = '0x2408'; s.kernelStack = ['B 的断点 PC=0x2408', 'PSW：用户态', '进程 B 的寄存器'];
        s.instr = '从 PCB 装入进程 B 的现场';
      }, '从进程 B 的 PCB 恢复寄存器与程序计数器，准备在 B 被打断的地方继续运行。',
        'PC 不同标志着确实切换到了另一个进程，而不是返回原程序。');
      node('中断返回', function (s) {
        s.kernelStack = []; s.mode = '用户态'; s.kern = false; s.psw = '用户态'; s.irq = '开中断';
        s.instr = 'IRET：恢复断点与 PSW';
      }, '执行中断返回指令，恢复 PSW 与断点，重新开中断，CPU 回到用户态。',
        'IRET 之后 CPU 回到被中断程序（此处为进程 B）的用户态断点。');
      node('继续运行', function (s) { s.pc = '0x240C'; s.instr = '进程 B 的下一条指令'; },
        '进程 B 从自己的断点继续执行。原进程 A 留在就绪队列等待下一次调度。',
        '中断处理结束，系统回到正常的进程并发推进状态。');
    }
    return { nodes: labels, snaps: snaps };
  }

  function renderStack(box, arr) {
    box.innerHTML = arr.length
      ? arr.map(function (x, i) { return '<div class="s-item' + (i === arr.length - 1 ? ' new' : '') + '">' + x + '</div>'; }).join('')
      : '<span class="s-empty">空</span>';
  }

  function render() {
    if (!steps.length) return;
    var s = steps[idx];
    el.stageTitle.textContent = '场景：' + (scene === 'syscall' ? '系统调用 read()' : '时钟中断响应') + ' · ' + s.label;
    el.clock.textContent = s.active + 1;
    el.stepCur.textContent = idx + 1;
    el.stepTotal.textContent = steps.length;
    el.timeCur.textContent = s.active + 1;
    el.timeTotal.textContent = nodes.length;
    el.stepDesc.textContent = s.desc;

    el.modeBox.className = 's-box' + (s.kern ? ' kern' : '');
    el.cpuMode.textContent = s.mode;
    el.cpuMode.className = 's-big ' + (s.kern ? 'k' : 'u');
    el.modeSub.textContent = s.kern ? '可执行特权指令，访问系统资源' : '只能执行非特权指令';
    el.pcVal.textContent = s.pc;
    el.instrVal.textContent = s.instr;
    el.pswVal.textContent = s.psw;
    el.irqVal.textContent = s.irq;

    el.flowTrack.innerHTML = nodes.map(function (n, i) {
      var cls = i < s.active ? ' past' : (i === s.active ? ' now' : '');
      return '<div class="s-step' + cls + '" data-i="' + i + '" title="跳转到 ' + n + '">' +
        '<div class="s-dot">' + (i + 1) + '</div><div class="s-lb">' + n + '</div></div>';
    }).join('');

    renderStack(el.userStack, s.userStack);
    renderStack(el.kernelStack, s.kernelStack);
    el.regNo.textContent = s.regNo;
    el.regArg.textContent = s.regArg;
    el.regRet.textContent = s.regRet;
    el.irqSrc.textContent = s.irqSrc;
    el.intBox.textContent = s.intText;

    el.statBody.innerHTML =
      '<tr><td>CPU 状态</td><td>' + s.mode + '</td><td>' + (s.kern ? '特权指令可用' : '非特权指令') + '</td></tr>' +
      '<tr><td>PC / 当前指令</td><td>' + s.pc + '</td><td>' + s.instr + '</td></tr>' +
      '<tr><td>PSW / 中断允许</td><td>' + s.psw + ' / ' + s.irq + '</td><td>关中断用于保护现场不被嵌套破坏</td></tr>' +
      '<tr><td>内核栈</td><td>' + (s.kernelStack.length ? s.kernelStack.length + ' 个现场项' : '空') + '</td><td>' +
      (s.kernelStack.length ? s.kernelStack.join('；') : '现场已恢复或保存至 PCB') + '</td></tr>' +
      '<tr><td>调用号 / 中断源</td><td>' + s.regNo + ' / ' + s.irqSrc + '</td><td>参数 ' + s.regArg + '，返回值 ' + s.regRet + '</td></tr>';

    el.btnPrev.disabled = idx === 0;
    el.btnNext.disabled = idx === steps.length - 1;
  }

  function rebuild() {
    stop();
    var built = buildScene(scene);
    nodes = built.nodes; steps = built.snaps; idx = 0;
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

  root.querySelectorAll('.algo-tab').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.algo-tab').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      scene = b.dataset.scene;
      rebuild();
    });
  });
  el.flowTrack.addEventListener('click', function (e) {
    var n = e.target.closest ? e.target.closest('.s-step') : null;
    if (!n) return;
    stop(); idx = parseInt(n.dataset.i, 10); render();
  });
  el.btnPlay.addEventListener('click', play);
  el.btnPrev.addEventListener('click', function () { stop(); if (idx > 0) { idx--; render(); } });
  el.btnNext.addEventListener('click', function () { stop(); if (idx < steps.length - 1) { idx++; render(); } });
  el.btnReset.addEventListener('click', function () { stop(); idx = 0; render(); });
  root.querySelectorAll('.speed-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.speed-btn').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on'); speed = parseFloat(b.dataset.speed);
      if (timer) { stop(); play(); }
    });
  });

  rebuild();
})();
