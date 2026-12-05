/* ============================================================
   操作系统引导流程 · 交互式演示（原生 JS，无依赖）
   BIOS/UEFI POST → MBR/GPT → BootLoader → 内核 → PID 1 → 用户进程
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };
  var el = {
    modeName: $('b14ModeName'), control: $('b14Control'), flow: $('b14Flow'),
    ctrlStrip: $('b14CtrlStrip'), mem: $('b14Mem'), struct: $('b14Struct'),
    stepCur: $('b14StepCur'), stepTotal: $('b14StepTotal'),
    reset: $('b14Reset'), prev: $('b14Prev'), play: $('b14Play'), next: $('b14Next'),
    desc: $('b14Desc'), statBody: $('b14StatBody'), code: $('b14Code')
  };
  if (!el.flow || !el.desc) return;

  var bootMode = 'bios', structMode = 'mono';
  var steps = [], idx = 0, timer = null, speed = 1;

  var FLOW = [
    { n: '加电自检', s: 'POST · 固件' },
    { n: '读取引导程序', s: 'MBR / GPT' },
    { n: '引导加载程序', s: 'GRUB2' },
    { n: '加载内核', s: 'vmlinuz' },
    { n: '初始化系统', s: 'PID 1' },
    { n: '启动用户进程', s: '服务 · 登录' }
  ];
  var MEM = [
    { id: 'firmware', name: '固件入口代码（ROM / Flash）' },
    { id: 'post', name: 'POST 自检程序与硬件信息表' },
    { id: 'bootcode', name: '' },
    { id: 'loader', name: 'BootLoader（GRUB2）及配置文件' },
    { id: 'kernel', name: '内核映像 vmlinuz（压缩）' },
    { id: 'kdata', name: '页表、中断向量与核心数据结构' },
    { id: 'rootfs', name: '根文件系统（initramfs / rootfs）' },
    { id: 'pid1', name: 'PID 1 进程（systemd / init）' },
    { id: 'service', name: '后台服务与登录进程 getty' }
  ];
  var CODE = [
    '① 加电 → CPU 复位 → 跳转到固件入口（BIOS / UEFI）',
    '② 固件 POST 自检 → 读取 MBR / GPT，定位引导程序',
    '③ BootLoader 装入内存 → 显示菜单、选择内核并传参',
    '④ 内核映像装入内存 → 解压、建立页表与核心数据结构',
    '⑤ 挂载根文件系统 → 启动 PID 1（systemd / init）',
    '⑥ PID 1 启动服务与 getty → 进入用户态，系统就绪'
  ];
  var STAGE_INFO = [
    { name: '加电自检', ctrl: 0, load: '固件与自检程序', act: 'POST 检测 CPU / 内存 / 外设' },
    { name: '读取引导程序', ctrl: 0, load: '', act: '读取首扇区或分区表' },
    { name: '引导加载程序', ctrl: 1, load: 'GRUB2 及配置', act: '选择内核、传递启动参数' },
    { name: '加载内核', ctrl: 2, load: 'vmlinuz + 页表', act: '解压入口、初始化核心结构' },
    { name: '初始化系统', ctrl: 3, load: 'rootfs + PID 1', act: '挂载根、启动初始进程' },
    { name: '启动用户进程', ctrl: 4, load: '服务与 getty', act: '进入用户态、系统就绪' }
  ];

  //  steps 定义：stage=-1 表示尚未加电；mem 为该时刻已装入内存的条目
  var DEF = [
    { stage: -1, mem: [], fresh: null, action: '系统尚未加电', code: -1,
      desc: '按下电源键之前，系统处于静止状态。引导的本质是控制权逐级移交：固件 → 引导程序 → 内核 → 初始进程 → 用户服务。' },
    { stage: 0, mem: ['firmware'], fresh: 'firmware', action: 'CPU 复位，跳到固件入口', code: 0,
      desc: '加电后 CPU 复位，指令指针被硬件固定到固件入口（传统 BIOS 为 0xFFFF0 附近的 ROM 地址），开始执行固件代码。' },
    { stage: 0, mem: ['firmware', 'post'], fresh: 'post', action: 'POST 加电自检', code: 0,
      desc: '固件执行 POST（Power-On Self-Test），检测 CPU、内存、显卡、键盘等外设是否正常工作，并建立设备与中断信息。此时控制权仍在固件手中。' },
    { stage: 1, mem: ['firmware', 'post', 'bootcode'], fresh: 'bootcode', action: '读取启动设备上的引导代码', code: 1,
      desc: '' },
    { stage: 1, mem: ['firmware', 'post', 'bootcode'], fresh: null, action: '控制权移交 BootLoader', code: 1,
      desc: '固件校验引导代码有效后跳转到其入口，控制权由固件移交给引导程序。注意：引导程序不等于内核，它的任务是把内核装入内存。' },
    { stage: 2, mem: ['firmware', 'post', 'bootcode', 'loader'], fresh: 'loader', action: 'GRUB2 装入内存并运行', code: 2,
      desc: 'BootLoader（如 GRUB2）被装入内存执行，读取 grub.cfg 显示启动菜单，允许用户选择内核版本并向内核传递启动参数。' },
    { stage: 2, mem: ['firmware', 'post', 'bootcode', 'loader'], fresh: null, action: '定位内核映像', code: 2,
      desc: '按配置从 /boot 分区找到压缩内核映像 vmlinuz 和 initramfs，准备好内存布局与内核命令行参数，准备把控制权交给内核。' },
    { stage: 3, mem: ['firmware', 'post', 'bootcode', 'loader', 'kernel'], fresh: 'kernel', action: '内核映像装入内存', code: 3,
      desc: 'BootLoader 把 vmlinuz 复制到内存中的约定位置并校验完整性，随后跳转到内核入口。此刻起控制权正式转给操作系统内核。' },
    { stage: 3, mem: ['firmware', 'post', 'bootcode', 'loader', 'kernel', 'kdata'], fresh: 'kdata', action: '内核解压与初始化', code: 3,
      desc: '内核自解压，建立页表并开启分页机制，初始化中断、进程调度、内存管理等核心数据结构，为运行第一个用户进程做准备。' },
    { stage: 4, mem: ['firmware', 'post', 'bootcode', 'loader', 'kernel', 'kdata', 'rootfs'], fresh: 'rootfs', action: '挂载根文件系统', code: 4,
      desc: '内核挂载根文件系统（必要时借助 initramfs 先加载磁盘驱动），切换根目录，使用户程序与文件可以访问。' },
    { stage: 4, mem: ['firmware', 'post', 'bootcode', 'loader', 'kernel', 'kdata', 'rootfs', 'pid1'], fresh: 'pid1', action: '创建并启动 PID 1', code: 4,
      desc: '内核创建第一个用户态进程 systemd / init，其 PID 为 1，是所有用户进程的祖先，负责按配置拉起整个系统。' },
    { stage: 5, mem: ['firmware', 'post', 'bootcode', 'loader', 'kernel', 'kdata', 'rootfs', 'pid1', 'service'], fresh: 'service', action: '启动服务与登录界面', code: 5,
      desc: 'PID 1 按运行目标启动网络、sshd 等后台服务，并派生 getty 提供登录界面；控制权转移到用户进程。' },
    { stage: 5, mem: ['firmware', 'post', 'bootcode', 'loader', 'kernel', 'kdata', 'rootfs', 'pid1', 'service'], fresh: null, action: '系统就绪', code: 5,
      desc: '用户登录后启动 shell，系统进入可用状态。引导程序已经退出历史舞台，此后由内核负责资源管理与进程调度。' }
  ];

  function controlName() {
    var names = bootMode === 'bios'
      ? ['固件 BIOS', 'BootLoader', '内核 kernel', 'PID 1', '用户进程']
      : ['固件 UEFI', 'BootLoader', '内核 kernel', 'PID 1', '用户进程'];
    return names;
  }
  function memName(id) {
    if (id === 'bootcode') {
      return bootMode === 'bios'
        ? '磁盘首扇区：MBR（446B 引导代码 + 分区表）'
        : 'GPT 分区表 + EFI 系统分区中的 bootx64.efi';
    }
    for (var i = 0; i < MEM.length; i++) if (MEM[i].id === id) return MEM[i].name;
    return id;
  }
  function ctrlIdx(stage) {
    if (stage < 0) return -1;
    if (stage <= 1) return 0;
    return stage - 1;
  }

  function simulate() {
    var out = DEF.map(function (d) {
      var s = Object.assign({}, d);
      s.control = d.stage < 0 ? '尚未加电' : controlName()[ctrlIdx(d.stage)];
      s.ctrlIdx = ctrlIdx(d.stage);
      if (d.action === '读取启动设备上的引导代码') {
        s.desc = bootMode === 'bios'
          ? '固件按启动顺序读取磁盘第一个扇区（512 字节）：MBR 中含 446 字节引导代码、64 字节分区表及结束标志 0x55AA，随后按其记录的分区继续引导。'
          : 'UEFI 固件读取 GPT 分区表，从 EFI 系统分区中加载 EFI 应用程序（如 bootx64.efi），支持 Secure Boot 签名校验与大容量磁盘。';
      }
      return s;
    });
    return out;
  }

  function highlight(name, stage) {
    if (structMode === 'mono') {
      if (stage === 3 && name === '内存管理') return true;
      if (stage === 4 && name === '文件系统') return true;
      if (stage === 5 && name === '进程调度') return true;
    } else {
      if (stage === 3 && name === '进程调度') return true;
      if (stage === 4 && name === '文件服务') return true;
      if (stage === 5 && name === 'IPC 消息传递') return true;
    }
    return false;
  }
  function chips(names, stage) {
    return names.map(function (n) {
      return '<span class="b14-srv' + (highlight(n, stage) ? ' hot' : '') + '">' + n + '</span>';
    }).join('');
  }
  function renderStruct(stage) {
    if (structMode === 'mono') {
      el.struct.innerHTML =
        '<div class="b14-zone k"><div class="zt">内核态（特权级 0）：所有服务共享同一地址空间，可直接调用</div>' +
        chips(['进程调度', '内存管理', '文件系统', '设备驱动', '网络协议', '系统调用接口'], stage) + '</div>' +
        '<div class="b14-zone u"><div class="zt">用户态：应用进程</div>' + chips(['shell', 'getty', 'systemd'], stage) + '</div>' +
        '<div class="b14-tip">一次系统调用即可完成服务，无进程切换，效率紧凑；但内核庞大，一处出错容易波及全局。</div>';
    } else {
      el.struct.innerHTML =
        '<div class="b14-zone u"><div class="zt">用户态：服务是独立进程，不进内核</div>' +
        chips(['文件服务', '网络服务', '设备驱动', '显示服务', 'systemd'], stage) + '</div>' +
        '<div class="b14-zone k2"><div class="zt">微内核（内核态）：只保留最小机制</div>' +
        chips(['进程调度', '中断处理', 'IPC 消息传递'], stage) + '</div>' +
        '<div class="b14-tip">用户服务之间不能直接调用，必须经内核消息传递；可靠、易扩展，但 IPC 与上下文切换开销大。</div>';
    }
  }

  function render() {
    if (!steps.length) return;
    var s = steps[idx], stage = s.stage;
    el.stepCur.textContent = idx + 1;
    el.stepTotal.textContent = steps.length;
    el.desc.textContent = s.desc;
    el.control.textContent = s.control;
    el.modeName.textContent = '引导方式：' + (bootMode === 'bios' ? '传统 BIOS + MBR' : 'UEFI + GPT') +
      '　|　结构：' + (structMode === 'mono' ? '宏内核' : '微内核');

    el.flow.innerHTML = FLOW.map(function (f, i) {
      var cls = 'b14-node' + (stage > i ? ' done' : '') + (stage === i ? ' active' : '');
      return '<div class="' + cls + '"><div class="n1">0' + (i + 1) + '</div><div class="n2">' + f.n + '</div><div class="n3">' + f.s + '</div></div>';
    }).join('');

    var ct = controlName();
    el.ctrlStrip.innerHTML = '<b>控制权移交：</b>' + ct.map(function (c, i) {
      var t = '<span class="b14-token' + (s.ctrlIdx > i ? ' past' : '') + (s.ctrlIdx === i ? ' now' : '') + '">' + c + '</span>';
      return (i ? '<span class="b14-arrow">→</span>' : '') + t;
    }).join('');

    var loaded = {};
    s.mem.forEach(function (m) { loaded[m] = 1; });
    el.mem.innerHTML = MEM.map(function (m) {
      var on = !!loaded[m.id];
      return '<div class="b14-mem' + (on ? ' on' : '') + (s.fresh === m.id ? ' fresh' : '') + '">' +
        '<span class="mdot"></span><span>' + (on ? memName(m.id) : '（未加载）' + memName(m.id)) + '</span></div>';
    }).join('');

    renderStruct(stage);

    el.statBody.innerHTML = STAGE_INFO.map(function (info, i) {
      if (i > stage) return '';
      var info2 = Object.assign({}, info);
      if (i === 1) info2.load = bootMode === 'bios' ? 'MBR 引导代码' : 'GPT + EFI 应用';
      return '<tr' + (i === stage ? ' style="background:var(--accent-soft)"' : '') + '><td>' + info2.name + '</td><td>' +
        ct[info2.ctrl] + '</td><td>' + info2.load + '</td><td>' + info2.act + '</td></tr>';
    }).join('');

    el.code.innerHTML = CODE.map(function (c, i) {
      return '<span' + (s.code === i ? ' class="hl"' : '') + '>' + c + '</span>';
    }).join('');

    el.prev.disabled = idx === 0;
    el.next.disabled = idx === steps.length - 1;
  }

  function rebuild() {
    steps = simulate();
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

  root.querySelectorAll('.algo-tab[data-boot]').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.algo-tab[data-boot]').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      bootMode = b.getAttribute('data-boot');
      stop(); rebuild();
    });
  });
  root.querySelectorAll('.algo-tab[data-struct]').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.algo-tab[data-struct]').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      structMode = b.getAttribute('data-struct');
      render();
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
