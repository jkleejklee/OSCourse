# -*- coding: utf-8 -*-
"""可视化演示页正文（HTML 片段）：ch1-4 / ch2-1 / ch2-3。专用样式写在各自片段开头。"""

BODIES = {}

BODIES["ch1-4"] = r"""
<div class="panel viz-panel">
<style>
.b14-tabs{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px}
.b14-flow{display:flex;gap:4px;overflow-x:auto;padding:6px 2px 10px}
.b14-node{flex:1 0 118px;min-width:118px;border:2px solid var(--line);border-radius:10px;background:var(--paper);padding:9px 6px;text-align:center;transition:.3s}
.b14-node .n1{font-size:11px;color:var(--ink-faint)}
.b14-node .n2{font-size:13px;font-weight:700;color:var(--ink);margin:3px 0}
.b14-node .n3{font-size:11px;color:var(--ink-faint)}
.b14-node.done{border-color:#5AD8A6;background:#ECF5EE}
.b14-node.active{border-color:var(--accent);background:var(--accent-soft);transform:translateY(-3px);box-shadow:0 4px 12px rgba(31,92,153,.15)}
.b14-node.active .n2{color:var(--accent-deep)}
.b14-ctrl{display:flex;flex-wrap:wrap;align-items:center;gap:6px;background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:9px 12px;margin-bottom:12px;font-size:12px;color:var(--ink-soft)}
.b14-token{padding:4px 9px;border-radius:14px;border:1px solid var(--line);background:var(--paper);transition:.3s}
.b14-token.past{border-color:#5AD8A6;color:#3E8E5A;background:#ECF5EE}
.b14-token.now{border-color:var(--accent);color:var(--accent-deep);background:var(--accent-soft);font-weight:700}
.b14-arrow{color:#AAB4C2}
.b14-mems{display:flex;flex-direction:column;gap:6px;min-height:160px}
.b14-mem{display:flex;align-items:center;gap:8px;border:1px dashed var(--line);border-radius:7px;padding:6px 9px;font-size:12px;color:var(--ink-faint);background:var(--paper);transition:.3s}
.b14-mem.on{border-style:solid;border-color:#5AD8A6;background:#ECF5EE;color:var(--ink)}
.b14-mem .mdot{width:9px;height:9px;border-radius:50%;background:#CBD5E0;flex:0 0 9px}
.b14-mem.on .mdot{background:#3E8E5A}
.b14-mem.fresh{animation:b14pop .4s ease}
@keyframes b14pop{from{transform:scale(.94);opacity:.35}to{transform:none;opacity:1}}
.b14-zone{border:2px solid var(--line);border-radius:9px;padding:9px;margin-bottom:8px}
.b14-zone.k{border-color:#1F5C99;background:#E8F1F9}
.b14-zone.u{border-color:#5AD8A6;background:#ECF5EE}
.b14-zone.k2{border-color:#C25450;background:#FBEFEF}
.b14-zone .zt{font-size:11.5px;font-weight:700;margin-bottom:7px;color:var(--ink-soft)}
.b14-srv{display:inline-block;margin:0 5px 5px 0;padding:5px 9px;border-radius:6px;background:var(--paper);border:1px solid var(--line);color:var(--ink);font-size:11.5px}
.b14-srv.hot{background:var(--accent);color:#fff;border-color:var(--accent)}
.b14-tip{font-size:11.5px;color:var(--ink-faint);line-height:1.65}
.b14-code{font-size:12px;line-height:1.75;color:var(--ink-soft)}
.b14-code span{display:block;padding:1px 8px;border-radius:4px}
.b14-code span.hl{background:var(--accent-soft);color:var(--accent-deep);font-weight:700}
</style>

<h2 class="sec">操作系统结构、引导与虚拟机 · 交互式动画演示</h2>
<p class="viz-intro">从按下电源键到出现登录界面，控制权沿着<strong>固件 → 引导程序 → 内核 → 初始进程 → 用户服务</strong>逐级移交。这里逐步演示 POST 自检、读取 MBR/GPT、加载内核、初始化系统等关键节点，并在每一步标出"控制权在谁手里、内存中新装入什么"。还可切换 BIOS/UEFI 与宏内核/微内核，观察结构差异。</p>

<div class="b14-tabs viz-toolbar">
  <div class="algo-tabs" role="tablist">
    <button type="button" class="algo-tab on" data-boot="bios">传统 BIOS + MBR</button>
    <button type="button" class="algo-tab" data-boot="uefi">UEFI + GPT</button>
  </div>
  <div class="algo-tabs" role="tablist">
    <button type="button" class="algo-tab on" data-struct="mono">宏内核结构</button>
    <button type="button" class="algo-tab" data-struct="micro">微内核结构</button>
  </div>
</div>

<div class="viz-stage">
  <div class="stage-head">
    <span class="policy-name" id="b14ModeName">引导方式：传统 BIOS + MBR</span>
    <span class="clock">控制权：<b id="b14Control">尚未加电</b></span>
  </div>

  <div class="b14-flow" id="b14Flow"></div>
  <div class="b14-ctrl" id="b14CtrlStrip"></div>

  <div class="stage-grid" style="grid-template-columns:1.15fr 1fr">
    <div class="stage-col">
      <div class="col-title">内存加载情况 Memory</div>
      <div class="b14-mems" id="b14Mem"></div>
    </div>
    <div class="stage-col">
      <div class="col-title">内核结构 Kernel Structure</div>
      <div class="b14-struct" id="b14Struct"></div>
    </div>
  </div>
</div>

<div class="viz-controls">
  <span class="step-info">步骤 <b id="b14StepCur">1</b> / <b id="b14StepTotal">1</b></span>
  <button type="button" class="ctrl-btn" id="b14Reset" title="重置">⟲</button>
  <button type="button" class="ctrl-btn" id="b14Prev" title="上一步">◀</button>
  <button type="button" class="ctrl-btn play" id="b14Play" title="播放/暂停">▶</button>
  <button type="button" class="ctrl-btn" id="b14Next" title="下一步">▶|</button>
  <div class="speed-ctrl">
    <button type="button" class="speed-btn" data-speed="0.5">0.5×</button>
    <button type="button" class="speed-btn on" data-speed="1">1×</button>
    <button type="button" class="speed-btn" data-speed="2">2×</button>
  </div>
</div>

<div class="viz-stats">
  <div class="stats-title">本步状态说明</div>
  <div class="step-desc" id="b14Desc">点击播放或下一步，跟随控制权走完整个引导过程。</div>
  <div class="table-wrap">
    <table class="viz-table">
      <thead><tr><th>阶段</th><th>控制权</th><th>新加载内容</th><th>关键动作</th></tr></thead>
      <tbody id="b14StatBody"></tbody>
    </table>
  </div>
</div>

<div class="compare-area">
  <div class="stats-title">结构对照</div>
  <div class="compare-note">
    <div class="cn ok"><b>宏内核</b>：调度、内存、文件系统、驱动等都在内核态同一地址空间，一次系统调用即可完成服务，效率高；但体量大，一处出错可能波及全局。</div>
    <div class="cn"><b>微内核</b>：只保留调度、中断与 IPC 等最小机制，文件服务、驱动作为用户态进程；可靠、易扩展，但服务间需消息传递，上下文切换开销大。</div>
    <div class="cn"><b>BIOS/MBR</b>：实模式启动、分区表容量受限（约 2TB）、无安全启动；<b>UEFI/GPT</b>：支持大磁盘与安全启动 Secure Boot，直接加载 EFI 应用。</div>
    <div class="cn"><b>虚拟机</b>：类型 1 的 VMM 直接运行在硬件上；类型 2 的 VMM 作为程序运行在宿主 OS 之上，判断标准是 VMM 下面有没有完整宿主 OS。</div>
  </div>
</div>

<div class="code-area">
  <div class="stats-title">引导流程伪代码（高亮当前阶段）</div>
  <div class="b14-code" id="b14Code"></div>
</div>
</div>
"""

BODIES["ch2-1"] = r"""
<div class="panel viz-panel">
<style>
.b21-evt{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-bottom:14px}
.b21-evt .et{font-size:12.5px;color:var(--ink-soft);margin-right:2px}
.b21-evt button{font-family:inherit;font-size:12.5px;border:1px solid var(--line);background:var(--paper);color:var(--ink-soft);border-radius:7px;padding:7px 12px;cursor:pointer;transition:.15s}
.b21-evt button:hover{border-color:var(--accent);color:var(--accent-deep)}
.b21-cols{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.b21-col{border:1px solid var(--line);border-radius:9px;background:var(--bg);padding:8px;min-height:232px;transition:.3s}
.b21-col.hot{border-color:var(--accent);box-shadow:0 0 0 2px var(--accent-soft)}
.b21-ct{font-size:12px;font-weight:700;text-align:center;padding:5px 0;margin-bottom:9px;border-radius:6px;color:#fff}
.b21-card{border:1px solid var(--line);border-radius:8px;background:var(--paper);padding:7px 8px;margin-bottom:7px;font-size:11.5px;box-shadow:0 1px 3px rgba(27,36,48,.07);animation:b21in .35s ease}
@keyframes b21in{from{opacity:0;transform:translateY(-9px) scale(.96)}to{opacity:1;transform:none}}
.b21-card.now{border-color:var(--accent);border-width:2px;box-shadow:0 2px 10px rgba(31,92,153,.2)}
.b21-card .cn2{font-weight:700;color:var(--ink);display:flex;align-items:center;gap:5px}
.b21-card .dot{width:9px;height:9px;border-radius:50%;display:inline-block}
.b21-card .cs{color:var(--ink-faint);margin-top:4px;line-height:1.5}
.b21-card .cs b{color:var(--ink-soft)}
.b21-cpu{display:flex;align-items:center;gap:10px;background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:8px 12px;margin-bottom:9px;font-size:12.5px;color:var(--ink-soft)}
.b21-cpu .badge{border-radius:6px;padding:3px 10px;background:var(--accent);color:#fff;font-weight:700}
.b21-cpu .idle{color:var(--ink-faint);font-style:italic}
.b21-trans{background:var(--accent-soft);border-left:3px solid var(--accent);border-radius:7px;padding:7px 11px;font-size:12.5px;color:var(--accent-deep);margin-bottom:11px}
.b21-counts{display:flex;flex-wrap:wrap;gap:8px;font-size:12px;color:var(--ink-soft)}
.b21-counts span{border:1px solid var(--line);border-radius:14px;padding:4px 10px;background:var(--paper)}
.b21-counts b{font-family:var(--mono);color:var(--accent-deep);font-size:14px}
@media(max-width:760px){.b21-cols{grid-template-columns:repeat(2,1fr)}}
</style>

<h2 class="sec">进程与线程 · 交互式动画演示</h2>
<p class="viz-intro">进程是资源分配的基本单位，PCB 是它存在的唯一标志。五状态模型描述了进程从创建到终止的完整生命周期。这里让多个进程卡片在<strong>创建 / 就绪 / 运行 / 阻塞 / 终止</strong>五个状态列之间真实移动，逐步观察调度、时间片到、等待 I/O、I/O 完成唤醒等转换。注意：<strong>阻塞态不能直接回到运行态</strong>，必须先转就绪重新排队。</p>

<div class="b21-evt viz-toolbar">
  <span class="et">触发事件（跳到下一次发生）：</span>
  <button type="button" class="evt-btn" data-evt="slice">时间片到</button>
  <button type="button" class="evt-btn" data-evt="io">等待 I/O</button>
  <button type="button" class="evt-btn" data-evt="done">I/O 完成</button>
</div>

<div class="viz-stage">
  <div class="stage-head">
    <span class="policy-name">进程五状态转换模型</span>
    <span class="clock">单 CPU · 可抢占调度</span>
  </div>
  <div class="b21-cpu">CPU：<span id="b21Cpu" class="idle">空闲</span></div>
  <div class="b21-trans" id="b21Trans">本次转换：等待开始</div>

  <div class="b21-cols">
    <div class="b21-col" id="b21ColNew"><div class="b21-ct" style="background:#E8A33D">创建态 New</div><div class="b21-cards" id="b21C0"></div></div>
    <div class="b21-col" id="b21ColReady"><div class="b21-ct" style="background:#1F5C99">就绪态 Ready</div><div class="b21-cards" id="b21C1"></div></div>
    <div class="b21-col" id="b21ColRun"><div class="b21-ct" style="background:#3E8E5A">执行态 Running</div><div class="b21-cards" id="b21C2"></div></div>
    <div class="b21-col" id="b21ColBlock"><div class="b21-ct" style="background:#C25450">阻塞态 Blocked</div><div class="b21-cards" id="b21C3"></div></div>
    <div class="b21-col" id="b21ColExit"><div class="b21-ct" style="background:#7A8699">终止态 Exit</div><div class="b21-cards" id="b21C4"></div></div>
  </div>
</div>

<div class="viz-controls">
  <span class="step-info">步骤 <b id="b21StepCur">1</b> / <b id="b21StepTotal">1</b></span>
  <button type="button" class="ctrl-btn" id="b21Reset" title="重置">⟲</button>
  <button type="button" class="ctrl-btn" id="b21Prev" title="上一步">◀</button>
  <button type="button" class="ctrl-btn play" id="b21Play" title="播放/暂停">▶</button>
  <button type="button" class="ctrl-btn" id="b21Next" title="下一步">▶|</button>
  <div class="speed-ctrl">
    <button type="button" class="speed-btn" data-speed="0.5">0.5×</button>
    <button type="button" class="speed-btn on" data-speed="1">1×</button>
    <button type="button" class="speed-btn" data-speed="2">2×</button>
  </div>
</div>

<div class="viz-stats">
  <div class="stats-title">本步状态说明</div>
  <div class="step-desc" id="b21Desc">点击播放或下一步，观察三个进程在五状态之间的迁移。</div>
  <div class="b21-counts" id="b21Counts"></div>
  <div class="table-wrap" style="margin-top:12px">
    <table class="viz-table">
      <thead><tr><th>进程</th><th>当前状态</th><th>占用 CPU 单位</th><th>等待事件</th><th>说明</th></tr></thead>
      <tbody id="b21StatBody"></tbody>
    </table>
  </div>
</div>

<div class="compare-area">
  <div class="stats-title">转换规则要点</div>
  <div class="compare-note">
    <div class="cn ok"><b>创建 → 就绪</b>：创建完成并调入内存后进入就绪队列；<b>就绪 → 运行</b>：被调度程序选中，获得 CPU。</div>
    <div class="cn"><b>运行 → 阻塞</b>：进程主动请求 I/O 或等待事件，是<strong>主动</strong>行为；<b>阻塞 → 就绪</b>：I/O 完成由中断唤醒，不能直接回运行态。</div>
    <div class="cn"><b>运行 → 就绪</b>：时间片到或被更高优先级进程抢占，被动让出 CPU；<b>运行 → 终止</b>：运行结束或异常退出，回收 PCB 与资源。</div>
    <div class="cn"><b>进程 vs 线程</b>：进程是资源分配单位、地址空间独立；线程是 CPU 调度单位，同进程内共享代码、数据、堆，各自私有栈与寄存器。</div>
  </div>
</div>
</div>
"""

BODIES["ch2-3"] = r"""
<div class="panel viz-panel">
<style>
.b23-threads{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:10px}
.b23-th{flex:1 1 220px;border:2px solid var(--line);border-radius:9px;padding:9px 11px;background:var(--paper);font-size:12px;transition:.3s}
.b23-th.run{border-color:var(--accent);background:var(--accent-soft)}
.b23-th.block{border-color:#C25450;background:#FBEFEF}
.b23-th .tt{font-weight:700;color:var(--ink);margin-bottom:4px}
.b23-th .ts{color:var(--ink-soft)}
.b23-th .tw{font-size:11px;color:#A96A17;margin-top:3px}
.b23-buf{display:flex;gap:7px;flex-wrap:wrap;margin:8px 0}
.b23-slot{width:80px;height:68px;border:2px solid var(--line);border-radius:9px;background:var(--paper);display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:12px;color:var(--ink-faint);transition:.3s}
.b23-slot.full{border-color:#3E8E5A;background:#ECF5EE;color:#2E6E43;font-weight:700}
.b23-slot.hot{border-color:var(--accent);transform:translateY(-3px);box-shadow:0 3px 10px rgba(31,92,153,.2)}
.b23-slot .ix{font-size:10px;color:var(--ink-faint)}
.b23-slot .prod{font-size:17px;font-weight:800}
.b23-sems{display:flex;flex-wrap:wrap;gap:8px;margin:9px 0}
.b23-sem{border:1px solid var(--line);border-radius:8px;padding:7px 11px;background:var(--bg);font-size:12px;color:var(--ink-soft);min-width:126px;transition:.2s}
.b23-sem.hot{border-color:var(--accent);background:var(--accent-soft)}
.b23-sem b{font-family:var(--mono);font-size:16px;color:var(--accent-deep);margin-left:5px}
.b23-sem .q{font-size:11px;color:#A96A17;display:block;margin-top:3px}
.b23-code{font-size:11.5px;line-height:1.6;color:var(--ink-soft);background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:8px 10px;margin-top:10px}
.b23-code span{display:block;padding:0 7px;border-radius:4px;white-space:pre-wrap}
.b23-code span.hl{background:var(--accent-soft);color:var(--accent-deep);font-weight:700}
.b23-ph{display:grid;grid-template-columns:repeat(5,1fr);gap:7px}
.b23-p{border:2px solid var(--line);border-radius:9px;padding:8px 4px;text-align:center;background:var(--paper);font-size:11.5px;transition:.3s}
.b23-p.eat{border-color:#3E8E5A;background:#ECF5EE}
.b23-p.wait{border-color:#C25450;background:#FBEFEF}
.b23-p.think{border-color:#1F5C99;background:#E8F1F9}
.b23-p.hungry{border-color:#F6BD16;background:#FFF6E9}
.b23-p .nm{font-weight:700;color:var(--ink)}
.b23-p .st{margin:4px 0;color:var(--ink-soft)}
.b23-p .ck{font-size:10px;color:var(--ink-faint)}
.b23-chop{display:inline-block;width:9px;height:9px;border-radius:50%;background:#CBD5E0;margin:0 1px}
.b23-chop.on{background:#3E8E5A}
.b23-rw{display:flex;flex-wrap:wrap;gap:9px;align-items:center;margin:9px 0}
.b23-rw .rwbox{border:1px solid var(--line);border-radius:8px;padding:7px 11px;background:var(--paper);font-size:12px;color:var(--ink-soft)}
.b23-rw .rwbox b{color:var(--accent-deep);font-size:15px;font-family:var(--mono)}
.b23-owner{font-weight:700;color:#C25450}
.b23-hint{font-size:11.5px;color:var(--ink-faint);line-height:1.6;margin:6px 0}
@media(max-width:760px){.b23-ph{grid-template-columns:repeat(2,1fr)}}
</style>

<h2 class="sec">同步与互斥 · 交互式动画演示</h2>
<p class="viz-intro">信号量是实现同步与互斥的核心工具：<strong>P 操作使信号量减一，减到负数则阻塞；V 操作加一并唤醒等待者</strong>。这里以缓冲区为舞台，逐步演示生产者/消费者执行 P(empty)、P(mutex)、P(full) 的顺序，以及临界区互斥、阻塞与唤醒全过程；还可切换到<strong>读者-写者</strong>与<strong>哲学家进餐</strong>两个经典问题，对比各自如何用信号量避免冲突与死锁。</p>

<div class="viz-toolbar">
  <div class="algo-tabs" role="tablist">
    <button type="button" class="algo-tab on" data-sim="pc">生产者-消费者</button>
    <button type="button" class="algo-tab" data-sim="rw">读者-写者</button>
    <button type="button" class="algo-tab" data-sim="ph">哲学家进餐</button>
  </div>
  <div class="quantum-ctrl">
    <label for="b23N">缓冲区槽数 N = <b id="b23NVal">4</b></label>
    <input type="range" id="b23N" min="3" max="5" value="4">
  </div>
</div>

<div class="viz-stage">
  <div class="stage-head">
    <span class="policy-name" id="b23ModeName">经典问题：生产者-消费者</span>
    <span class="clock">PV 操作逐步演示</span>
  </div>

  <!-- 生产者-消费者 -->
  <div id="b23PcStage">
    <div class="b23-threads">
      <div class="b23-th" id="b23ProdState"><div class="tt">生产者 Producer</div><div class="ts">状态：就绪</div></div>
      <div class="b23-th" id="b23ConsState"><div class="tt">消费者 Consumer</div><div class="ts">状态：就绪</div></div>
    </div>
    <div class="col-title">缓冲区 Buffer（圆形队列）</div>
    <div class="b23-buf" id="b23Buffer"></div>
    <div class="col-title" id="b23InOut">in = 0 , out = 0</div>
    <div class="b23-sems">
      <div class="b23-sem" id="b23SemEmpty">empty<b>4</b><span class="q" id="b23WaitEmpty">等待队列：空</span></div>
      <div class="b23-sem" id="b23SemFull">full<b>0</b><span class="q" id="b23WaitFull">等待队列：空</span></div>
      <div class="b23-sem" id="b23SemMutex">mutex<b>1</b><span class="q" id="b23WaitMutex">等待队列：空</span></div>
    </div>
    <div class="b21-counts"><span>已生产 <b id="b23Produced">0</b></span><span>已消费 <b id="b23Consumed">0</b></span></div>
    <div class="b23-code" id="b23PcCode"></div>
  </div>

  <!-- 读者-写者 -->
  <div id="b23RwStage" hidden>
    <div class="b23-rw">
      <div class="rwbox">读计数 rc <b id="b23Rc">0</b></div>
      <div class="rwbox">读互斥 rw <b id="b23RwSem">1</b></div>
      <div class="rwbox">保护 rc 的 mutex <b id="b23MutexSem">1</b></div>
      <div class="rwbox">共享区归属：<span class="b23-owner" id="b23RwOwner">空闲</span></div>
    </div>
    <div class="b23-threads">
      <div class="b23-th" id="b23RwReaders"><div class="tt">读者 Readers</div><div class="ts">R1 思考 · R2 思考</div></div>
      <div class="b23-th" id="b23RwWriter"><div class="tt">写者 Writer</div><div class="ts">W1 未到达</div></div>
    </div>
    <div class="b23-sem" id="b23RwWait">等待队列：空</div>
    <div class="b23-hint">读-读允许并发；读-写、写-写互斥。首个读者用 P(rw) 锁住共享区，最后离开的读者用 V(rw) 释放，因此读者可连续进入，写者需等待所有读者离开。</div>
    <div class="b23-code" id="b23RwCode"></div>
  </div>

  <!-- 哲学家进餐 -->
  <div id="b23PhStage" hidden>
    <div class="b23-rw">
      <div class="rwbox">room（最多同时取筷人数）<b id="b23PhRoom">4</b></div>
      <div class="rwbox">等待 room：<span id="b23PhWait" class="b23-owner">空</span></div>
    </div>
    <div class="b23-ph" id="b23PhTable"></div>
    <div class="b23-hint">五位哲学家围坐一圈，筷子位于相邻两人之间。用信号量 room 初值 4 限制"最多四人同时拿筷子"，必有一人的邻居不在拿筷，因此不会出现人人持有一根筷子互相等待的环形死锁。</div>
    <div class="b23-code" id="b23PhCode"></div>
  </div>
</div>

<div class="viz-controls">
  <span class="step-info">步骤 <b id="b23StepCur">1</b> / <b id="b23StepTotal">1</b></span>
  <button type="button" class="ctrl-btn" id="b23Reset" title="重置">⟲</button>
  <button type="button" class="ctrl-btn" id="b23Prev" title="上一步">◀</button>
  <button type="button" class="ctrl-btn play" id="b23Play" title="播放/暂停">▶</button>
  <button type="button" class="ctrl-btn" id="b23Next" title="下一步">▶|</button>
  <div class="speed-ctrl">
    <button type="button" class="speed-btn" data-speed="0.5">0.5×</button>
    <button type="button" class="speed-btn on" data-speed="1">1×</button>
    <button type="button" class="speed-btn" data-speed="2">2×</button>
  </div>
</div>

<div class="viz-stats">
  <div class="stats-title">本步状态说明</div>
  <div class="step-desc" id="b23Desc">点击播放或下一步，逐步观察 PV 操作与阻塞唤醒。</div>
  <div class="table-wrap">
    <table class="viz-table">
      <thead id="b23StatHead"></thead>
      <tbody id="b23StatBody"></tbody>
    </table>
  </div>
</div>

<div class="compare-area">
  <div class="stats-title">三个经典问题对照</div>
  <div class="compare-note">
    <div class="cn ok"><b>生产者-消费者</b>：empty/full 保证同步（空则不取、满则不放），mutex 保证同一时刻只有一个进程访问缓冲区；必须先 P(empty/full) 再 P(mutex)，否则可能死锁。</div>
    <div class="cn"><b>读者-写者</b>：mutex 保护读计数 rc，rw 实现写者互斥；用 rc 判断首个/最后读者，使多个读者可并发读、写者独占写。</div>
    <div class="cn"><b>哲学家进餐</b>：既不让未拿到两根筷子的人占着不放，也用 room 限制并发取筷人数，从"请求和保持"与"循环等待"两个角度破坏死锁条件。</div>
    <div class="cn"><b>易错点</b>：V 操作顺序在临界区外；P(mutex) 必须在访问共享数据前，V(mutex) 必须在访问之后；阻塞的进程由其他进程的 V 操作唤醒，不能自行恢复。</div>
  </div>
</div>
</div>
"""
