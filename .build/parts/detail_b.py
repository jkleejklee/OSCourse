# -*- coding: utf-8 -*-
"""ch1-4 / ch2-1 / ch2-2 详解页正文（HTML 片段，插图均为本地内联 SVG）。"""

BODIES = {}

BODIES["ch1-4"] = r"""
<div class="panel">
<h2 class="sec">操作系统结构 · 一图解构</h2>

<figure>
<svg viewBox="0 0 860 360" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="宏内核与微内核结构对比图">
  <defs>
    <marker id="c1ipc" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#3E8E5A"/></marker>
  </defs>
  <rect width="860" height="360" fill="#fff"/>
  <text x="430" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">宏内核与微内核：服务放在哪里，决定了结构与特性</text>

  <!-- 左：宏内核 -->
  <text x="220" y="54" text-anchor="middle" font-size="14" font-weight="700" fill="#16467A">宏内核（单体内核）</text>
  <rect x="28" y="66" width="384" height="222" rx="12" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="44" y="88" font-size="12" fill="#1F5C99">内核态：所有服务在同一地址空间、可直接调用</text>
  <g font-size="12.5" fill="#fff" font-weight="700" text-anchor="middle">
    <rect x="44" y="100" width="168" height="34" rx="6" fill="#1F5C99"/><text x="128" y="122">进程调度</text>
    <rect x="228" y="100" width="168" height="34" rx="6" fill="#1F5C99"/><text x="312" y="122">内存管理</text>
    <rect x="44" y="146" width="168" height="34" rx="6" fill="#1F5C99"/><text x="128" y="168">文件系统</text>
    <rect x="228" y="146" width="168" height="34" rx="6" fill="#1F5C99"/><text x="312" y="168">设备驱动</text>
    <rect x="44" y="192" width="168" height="34" rx="6" fill="#1F5C99"/><text x="128" y="214">网络协议</text>
    <rect x="228" y="192" width="168" height="34" rx="6" fill="#1F5C99"/><text x="312" y="214">系统调用接口</text>
  </g>
  <text x="220" y="262" text-anchor="middle" font-size="12" fill="#7A8699">一次系统调用即可完成服务，无进程切换</text>

  <!-- 右：微内核 -->
  <text x="642" y="54" text-anchor="middle" font-size="14" font-weight="700" fill="#2E6E43">微内核</text>
  <rect x="452" y="66" width="380" height="150" rx="12" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="2"/>
  <text x="468" y="88" font-size="12" fill="#3E8E5A">用户态：服务是独立进程，不进内核</text>
  <g font-size="12.5" fill="#fff" font-weight="700" text-anchor="middle">
    <rect x="468" y="100" width="168" height="38" rx="6" fill="#3E8E5A"/><text x="552" y="125">文件服务</text>
    <rect x="652" y="100" width="168" height="38" rx="6" fill="#3E8E5A"/><text x="736" y="125">网络服务</text>
    <rect x="468" y="150" width="168" height="38" rx="6" fill="#3E8E5A"/><text x="552" y="175">设备驱动</text>
    <rect x="652" y="150" width="168" height="38" rx="6" fill="#3E8E5A"/><text x="736" y="175">显示服务</text>
  </g>
  <path d="M540 190 L540 228" stroke="#3E8E5A" stroke-width="2" marker-end="url(#c1ipc)" fill="none"/>
  <path d="M740 190 L740 228" stroke="#3E8E5A" stroke-width="2" marker-end="url(#c1ipc)" fill="none"/>
  <rect x="452" y="232" width="380" height="56" rx="10" fill="#FBEFEF" stroke="#C25450" stroke-width="2"/>
  <text x="642" y="254" text-anchor="middle" font-size="13" font-weight="700" fill="#C25450">微内核（内核态）</text>
  <text x="642" y="275" text-anchor="middle" font-size="12" fill="#7A8699">只留调度、中断、IPC 等最小功能</text>

  <text x="220" y="316" text-anchor="middle" font-size="12" fill="#1F5C99">优点：调用高效紧凑　缺点：庞大、一处出错易波及全局</text>
  <text x="642" y="316" text-anchor="middle" font-size="12" fill="#3E8E5A">优点：可靠、易扩展　缺点：IPC 与上下文切换开销大</text>
  <text x="430" y="344" text-anchor="middle" font-size="11.5" fill="#7A8699">用户服务之间不能直接调用，必须经过内核的消息传递</text>
</svg>
<figcaption>宏内核把所有主要服务放进内核态，微内核以足够小的内核基于客户/服务器模式保留进程管理、低级存储管理与中断处理，其余服务放在用户态</figcaption>
</figure>

<div class="def">
  <div class="label">结构定义</div>
  <strong>宏内核</strong>把进程管理、内存管理、文件系统、驱动等大部分功能组织成一个运行在内核态的整体；<strong>微内核</strong>应用机制与策略分离原理、采用面向对象技术，以足够小的内核基于客户/服务器模式，保留进程管理、低级存储器管理、中断和陷入处理等基本功能，把文件系统、驱动等作为用户态服务器实现。
</div>

<div class="grid">
  <div class="card"><h5>分层结构 <span class="tag">按层调用</span></h5><p>系统分为若干层，每层只使用下层提供的功能。结构清晰、便于调试验证；层数过多会降低效率。</p></div>
  <div class="card"><h5>模块化结构 <span class="tag g">动态组合</span></h5><p>按功能划分模块，模块间通过接口调用；现代宏内核多用可加载模块兼顾效率与灵活性。</p></div>
  <div class="card"><h5>外核 <span class="tag r">研究方向</span></h5><p>内核不提供传统 OS 中的进程、虚拟存储器等抽象，专注于物理资源的隔离（保护）与复用，由应用程序管理硬件资源；隔离性强但实现复杂。</p></div>
</div>
</div>

<div class="panel">
<h2 class="sec">系统引导 · 从加电到可用</h2>
<ol class="steps">
  <li><strong>加电自检</strong> —— 固件（BIOS 或 UEFI）检测 CPU、内存、外设。</li>
  <li><strong>定位引导程序</strong> —— 读取磁盘 MBR/GPT 上的 Boot Loader（如 GRUB2）。</li>
  <li><strong>加载内核</strong> —— 把内核映像装入内存并解压，初始化核心数据结构。</li>
  <li><strong>启动初始进程</strong> —— 挂载根文件系统，运行 PID 1（如 systemd）。</li>
  <li><strong>初始化服务</strong> —— 启动后台服务与登录界面，系统进入可用状态。</li>
</ol>

<figure>
<svg viewBox="0 0 860 260" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="操作系统引导流程">
  <defs>
    <marker id="c1boot" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="260" fill="#fff"/>
  <text x="430" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">引导流程：控制权逐级移交</text>
  <g font-size="12.5" text-anchor="middle">
    <rect x="21" y="62" width="146" height="92" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
    <text x="94" y="88" font-size="13" font-weight="700" fill="#16467A">加电自检</text>
    <text x="94" y="112" fill="#4A5568">BIOS / UEFI</text>
    <text x="94" y="134" fill="#7A8699">检测硬件</text>

    <rect x="189" y="62" width="146" height="92" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
    <text x="262" y="88" font-size="13" font-weight="700" fill="#16467A">读取引导程序</text>
    <text x="262" y="112" fill="#4A5568">MBR / GPT</text>
    <text x="262" y="134" fill="#7A8699">GRUB2 等</text>

    <rect x="357" y="62" width="146" height="92" rx="10" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="2"/>
    <text x="430" y="88" font-size="13" font-weight="700" fill="#2E6E43">加载内核</text>
    <text x="430" y="112" fill="#4A5568">vmlinuz</text>
    <text x="430" y="134" fill="#7A8699">解压入内存</text>

    <rect x="525" y="62" width="146" height="92" rx="10" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="2"/>
    <text x="598" y="88" font-size="13" font-weight="700" fill="#2E6E43">初始化系统</text>
    <text x="598" y="112" fill="#4A5568">挂载根文件系统</text>
    <text x="598" y="134" fill="#7A8699">启动 PID 1</text>

    <rect x="693" y="62" width="146" height="92" rx="10" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/>
    <text x="766" y="88" font-size="13" font-weight="700" fill="#A96A17">进入用户态</text>
    <text x="766" y="112" fill="#4A5568">systemd / init</text>
    <text x="766" y="134" fill="#7A8699">服务与登录</text>
  </g>
  <g stroke="#1F5C99" stroke-width="2" marker-end="url(#c1boot)" fill="none">
    <path d="M167 108 L187 108"/><path d="M335 108 L355 108"/>
    <path d="M503 108 L523 108"/><path d="M671 108 L691 108"/>
  </g>
  <rect x="21" y="178" width="404" height="58" rx="9" fill="#FBEFEF" stroke="#C25450"/>
  <text x="38" y="200" font-size="12.5" font-weight="700" fill="#C25450">传统 BIOS</text>
  <text x="38" y="222" font-size="12" fill="#4A5568">MBR 分区、实模式启动、磁盘容量受限（约 2TB）</text>
  <rect x="441" y="178" width="398" height="58" rx="9" fill="#ECF5EE" stroke="#3E8E5A"/>
  <text x="458" y="200" font-size="12.5" font-weight="700" fill="#2E6E43">UEFI</text>
  <text x="458" y="222" font-size="12" fill="#4A5568">GPT 分区、支持安全启动 Secure Boot、大磁盘</text>
</svg>
<figcaption>引导过程：固件 → 引导程序 → 内核 → 初始进程 → 用户服务，控制权逐段移交</figcaption>
</figure>

<div class="warn">
  <span class="label">注意</span><br>
  引导程序（Boot Loader）≠ 内核本身。引导程序的任务是把内核映像装入内存并把控制权交给它；内核解压和初始化发生在引导程序之后。
</div>
</div>

<div class="panel">
<h2 class="sec">虚拟机 · VMM 的两种类型</h2>

<figure>
<svg viewBox="0 0 860 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="类型1与类型2虚拟机管理程序对比">
  <defs>
    <marker id="c1vmm" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="320" fill="#fff"/>
  <text x="215" y="32" text-anchor="middle" font-size="14" font-weight="700" fill="#16467A">类型 1：裸金属型</text>
  <text x="645" y="32" text-anchor="middle" font-size="14" font-weight="700" fill="#2E6E43">类型 2：托管型</text>

  <!-- 类型1 -->
  <g font-size="12.5" text-anchor="middle" fill="#fff" font-weight="700">
    <rect x="48" y="56" width="158" height="52" rx="9" fill="#1F5C99"/><text x="127" y="87">客户机 A（OS+应用）</text>
    <rect x="222" y="56" width="158" height="52" rx="9" fill="#1F5C99"/><text x="301" y="87">客户机 B（OS+应用）</text>
  </g>
  <rect x="48" y="148" width="332" height="58" rx="10" fill="#FBEFEF" stroke="#C25450" stroke-width="2"/>
  <text x="214" y="172" text-anchor="middle" font-size="13" font-weight="700" fill="#C25450">VMM / Hypervisor</text>
  <text x="214" y="192" text-anchor="middle" font-size="11.5" fill="#7A8699">Xen / ESXi / Hyper-V</text>
  <rect x="48" y="234" width="332" height="58" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="214" y="269" text-anchor="middle" font-size="13" font-weight="700" fill="#16467A">物理硬件（CPU / 内存 / 设备）</text>
  <g stroke="#1F5C99" stroke-width="2" marker-end="url(#c1vmm)" fill="none">
    <path d="M214 234 L214 210"/><path d="M127 148 L127 110"/><path d="M301 148 L301 110"/>
  </g>

  <!-- 类型2 -->
  <g font-size="12.5" text-anchor="middle" fill="#fff" font-weight="700">
    <rect x="478" y="56" width="158" height="52" rx="9" fill="#3E8E5A"/><text x="557" y="87">客户机 A</text>
    <rect x="652" y="56" width="158" height="52" rx="9" fill="#3E8E5A"/><text x="731" y="87">客户机 B</text>
  </g>
  <rect x="478" y="148" width="332" height="44" rx="9" fill="#FBEFEF" stroke="#C25450" stroke-width="2"/>
  <text x="644" y="176" text-anchor="middle" font-size="12.5" font-weight="700" fill="#C25450">VMM（VMware Workstation / VirtualBox）</text>
  <rect x="478" y="206" width="332" height="44" rx="9" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/>
  <text x="644" y="234" text-anchor="middle" font-size="13" font-weight="700" fill="#A96A17">宿主操作系统 Host OS</text>
  <rect x="478" y="264" width="332" height="44" rx="9" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="644" y="292" text-anchor="middle" font-size="12.5" font-weight="700" fill="#16467A">物理硬件</text>
  <g stroke="#1F5C99" stroke-width="2" marker-end="url(#c1vmm)" fill="none">
    <path d="M644 264 L644 252"/><path d="M644 206 L644 194"/><path d="M557 148 L557 110"/><path d="M731 148 L731 110"/>
  </g>
</svg>
<figcaption>类型 1 的 VMM 直接运行在硬件上；类型 2 的 VMM 作为一个程序运行在宿主操作系统之上</figcaption>
</figure>

<div class="table-wrap">
<table>
<thead><tr><th>对比项</th><th>类型 1（裸金属）</th><th>类型 2（托管）</th></tr></thead>
<tbody>
<tr><td><strong>位置</strong></td><td>直接运行在物理硬件之上</td><td>运行在宿主操作系统之上</td></tr>
<tr><td><strong>性能</strong></td><td>高，无宿主 OS 额外开销</td><td>较低，需经过宿主 OS 调度</td></tr>
<tr><td><strong>典型例子</strong></td><td>Xen、VMware ESXi、Hyper-V</td><td>VMware Workstation、VirtualBox</td></tr>
</tbody>
</table>
</div>

<div class="trap">
  <span class="label">易错点</span><br>
  判断类型的唯一标准是<strong>VMM 下面有没有完整的宿主操作系统</strong>：有宿主 OS 才是类型 2。不要凭"能运行多个虚拟机"来判断，两种类型都能做到。
</div>
<div class="ok">
  <span class="label">要点</span><br>
  微内核与宏内核的核心权衡是<strong>"效率 vs 可靠性/可扩展性"</strong>；VMM 两种类型的核心权衡是<strong>"性能 vs 部署便捷性"</strong>。
</div>
</div>
"""

BODIES["ch2-1"] = r"""
<div class="panel">
<h2 class="sec">进程概念与五状态模型 · 一图解构</h2>

<div class="def">
  <div class="label">定义</div>
  进程是进程实体的运行过程，是系统进行资源分配和调度的<strong>一个独立单位</strong>；<strong>PCB（进程控制块）是与进程一一对应的专门数据结构、进程存在的唯一标志</strong>，其中保存进程标识、状态、程序计数器、寄存器现场、调度信息、地址空间和打开文件等全部信息。
</div>

<figure>
<svg viewBox="0 0 860 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="进程五状态转换图">
  <defs>
    <marker id="c2s" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="c2sr" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#C25450"/></marker>
  </defs>
  <rect width="860" height="320" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">进程五状态及其转换</text>

  <g font-size="13" font-weight="700" text-anchor="middle" fill="#fff">
    <rect x="40" y="70" width="130" height="50" rx="10" fill="#E8A33D"/><text x="105" y="101">创建态</text>
    <rect x="300" y="70" width="130" height="50" rx="10" fill="#1F5C99"/><text x="365" y="101">就绪态</text>
    <rect x="560" y="70" width="130" height="50" rx="10" fill="#3E8E5A"/><text x="625" y="101">执行态</text>
    <rect x="560" y="210" width="130" height="50" rx="10" fill="#C25450"/><text x="625" y="241">阻塞态</text>
    <rect x="300" y="210" width="130" height="50" rx="10" fill="#7A8699"/><text x="365" y="241">终止态</text>
  </g>

  <g stroke="#1F5C99" stroke-width="2" marker-end="url(#c2s)" fill="none">
    <path d="M170 95 L298 95"/>
    <path d="M430 120 L558 120"/>
    <path d="M560 235 L432 235"/>
    <path d="M555 112 L432 224"/>
  </g>
  <path d="M560 78 Q 495 40 430 78" stroke="#C25450" stroke-width="2" marker-end="url(#c2sr)" fill="none"/>
  <path d="M625 120 L625 208" stroke="#C25450" stroke-width="2" marker-end="url(#c2sr)" fill="none"/>

  <g font-size="11.5" fill="#4A5568">
    <text x="234" y="88" text-anchor="middle">创建完成</text>
    <text x="495" y="140" text-anchor="middle">调度选中，分配 CPU</text>
    <text x="495" y="56" text-anchor="middle" fill="#C25450">时间片到 / 被抢占</text>
    <text x="640" y="172" fill="#C25450">等待 I/O 或事件</text>
    <text x="495" y="255" text-anchor="middle">I/O 完成 / 事件发生</text>
    <text x="525" y="184" fill="#7A8699">运行结束</text>
  </g>
  <text x="430" y="300" text-anchor="middle" font-size="12" fill="#C25450">阻塞态不能直接回到执行态，必须先转就绪态等待再次调度</text>
</svg>
<figcaption>五状态模型：创建、就绪、执行、阻塞、终止，以及六种主要转换方向</figcaption>
</figure>
</div>

<div class="panel">
<h2 class="sec">进程 vs 线程 · 地址空间与实现模型</h2>

<figure>
<svg viewBox="0 0 860 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="进程与线程地址空间对比图">
  <rect width="860" height="340" fill="#fff"/>
  <text x="430" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">进程是资源容器，线程是其中的执行流</text>

  <!-- 左：单线程进程 -->
  <text x="215" y="54" text-anchor="middle" font-size="13.5" font-weight="700" fill="#16467A">进程 A（单线程）</text>
  <rect x="40" y="68" width="350" height="222" rx="12" fill="#fff" stroke="#1F5C99" stroke-width="2"/>
  <text x="56" y="90" font-size="11.5" fill="#7A8699">独立的虚拟地址空间</text>
  <g font-size="12.5" fill="#fff" text-anchor="middle" font-weight="700">
    <rect x="56" y="102" width="318" height="32" rx="5" fill="#1F5C99"/><text x="215" y="123">代码段</text>
    <rect x="56" y="142" width="318" height="32" rx="5" fill="#1F5C99"/><text x="215" y="163">数据段 / BSS</text>
    <rect x="56" y="182" width="318" height="32" rx="5" fill="#1F5C99"/><text x="215" y="203">堆（共享给线程）</text>
    <rect x="56" y="222" width="318" height="32" rx="5" fill="#E8A33D"/><text x="215" y="243">唯一的栈</text>
  </g>
  <text x="215" y="276" text-anchor="middle" font-size="11.5" fill="#7A8699">一份 PCB + 一个执行上下文</text>

  <!-- 右：多线程进程 -->
  <text x="645" y="54" text-anchor="middle" font-size="13.5" font-weight="700" fill="#2E6E43">进程 B（含两个线程）</text>
  <rect x="470" y="68" width="350" height="222" rx="12" fill="#fff" stroke="#3E8E5A" stroke-width="2"/>
  <text x="486" y="90" font-size="11.5" fill="#3E8E5A">同一地址空间：以下三段由两线程共享</text>
  <g font-size="12.5" fill="#fff" text-anchor="middle" font-weight="700">
    <rect x="486" y="102" width="318" height="30" rx="5" fill="#3E8E5A"/><text x="645" y="122">代码段（共享）</text>
    <rect x="486" y="140" width="318" height="30" rx="5" fill="#3E8E5A"/><text x="645" y="160">数据段 / 堆（共享）</text>
  </g>
  <rect x="486" y="182" width="152" height="62" rx="7" fill="#FBEFEF" stroke="#C25450" stroke-width="2"/>
  <text x="562" y="202" text-anchor="middle" font-size="12" font-weight="700" fill="#C25450">线程 1 私有</text>
  <text x="562" y="222" text-anchor="middle" font-size="11.5" fill="#4A5568">栈 · 寄存器 · TCB</text>
  <rect x="652" y="182" width="152" height="62" rx="7" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/>
  <text x="728" y="202" text-anchor="middle" font-size="12" font-weight="700" fill="#A96A17">线程 2 私有</text>
  <text x="728" y="222" text-anchor="middle" font-size="11.5" fill="#4A5568">栈 · 寄存器 · TCB</text>
  <text x="645" y="270" text-anchor="middle" font-size="11.5" fill="#7A8699">共享地址空间与资源，各线程独立执行</text>

  <text x="430" y="318" text-anchor="middle" font-size="12" fill="#7A8699">进程切换要换地址空间；同一进程内线程切换不换地址空间，所以开销更小</text>
</svg>
<figcaption>进程拥有独立地址空间；同进程内线程共享代码、数据、堆，各自私有栈、寄存器与线程控制块</figcaption>
</figure>

<div class="grid">
  <div class="card"><h5>用户级线程 ULT <span class="tag">内核不可见</span></h5><p>由用户态线程库管理，切换快；但某个线程阻塞会使整个进程阻塞，且不能利用多核并行。</p></div>
  <div class="card"><h5>内核级线程 KLT <span class="tag g">内核可见</span></h5><p>由内核创建、调度，一个线程阻塞不影响其他线程，可并行；切换需陷入内核，开销较大。</p></div>
  <div class="card"><h5>多线程模型 <span class="tag r">映射关系</span></h5><p>多对一（ULT→一个 KLT）、一对一（ULT↔KLT）、多对多（多个 ULT 复用多个 KLT）。</p></div>
</div>

<figure>
<svg viewBox="0 0 860 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="用户级线程与内核级线程的三种映射模型">
  <defs>
    <marker id="c2m" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#7A8699"/></marker>
  </defs>
  <rect width="860" height="240" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">ULT 与 KLT 的三种多线程模型</text>
  <g font-size="12" font-weight="700" text-anchor="middle" fill="#4A5568">
    <text x="145" y="52">多对一</text><text x="425" y="52">一对一</text><text x="705" y="52">多对多</text>
  </g>
  <g font-size="10" text-anchor="middle" fill="#fff" font-weight="700">
    <!-- 多对一：3 个 ULT 映射到 1 个 KLT -->
    <circle cx="70" cy="86" r="13" fill="#E8A33D"/><text x="70" y="90">U</text>
    <circle cx="145" cy="86" r="13" fill="#E8A33D"/><text x="145" y="90">U</text>
    <circle cx="220" cy="86" r="13" fill="#E8A33D"/><text x="220" y="90">U</text>
    <g stroke="#7A8699" stroke-width="1.6" marker-end="url(#c2m)" fill="none">
      <path d="M70 100 L138 132"/><path d="M145 100 L145 132"/><path d="M220 100 L152 132"/>
    </g>
    <circle cx="145" cy="148" r="16" fill="#1F5C99"/><text x="145" y="152">K</text>
    <rect x="95" y="184" width="100" height="26" rx="6" fill="#ECF5EE" stroke="#3E8E5A"/>
    <text x="145" y="201" font-size="11" fill="#2E6E43">1 核</text>
    <text x="145" y="230" font-size="11" fill="#C25450">一阻塞，全进程阻塞</text>

    <!-- 一对一：每个 ULT 对应一个 KLT -->
    <circle cx="340" cy="86" r="13" fill="#E8A33D"/><text x="340" y="90">U</text>
    <circle cx="425" cy="86" r="13" fill="#E8A33D"/><text x="425" y="90">U</text>
    <circle cx="510" cy="86" r="13" fill="#E8A33D"/><text x="510" y="90">U</text>
    <g stroke="#7A8699" stroke-width="1.6" marker-end="url(#c2m)" fill="none">
      <path d="M340 100 L340 132"/><path d="M425 100 L425 132"/><path d="M510 100 L510 132"/>
    </g>
    <circle cx="340" cy="148" r="16" fill="#1F5C99"/><text x="340" y="152">K</text>
    <circle cx="425" cy="148" r="16" fill="#1F5C99"/><text x="425" y="152">K</text>
    <circle cx="510" cy="148" r="16" fill="#1F5C99"/><text x="510" y="152">K</text>
    <rect x="360" y="184" width="130" height="26" rx="6" fill="#ECF5EE" stroke="#3E8E5A"/>
    <text x="425" y="201" font-size="11" fill="#2E6E43">多核并行</text>
    <text x="425" y="230" font-size="11" fill="#4A5568">并行好，切换开销大</text>

    <!-- 多对多：4 个 ULT 复用 2 个 KLT -->
    <circle cx="620" cy="86" r="13" fill="#E8A33D"/><text x="620" y="90">U</text>
    <circle cx="675" cy="86" r="13" fill="#E8A33D"/><text x="675" y="90">U</text>
    <circle cx="735" cy="86" r="13" fill="#E8A33D"/><text x="735" y="90">U</text>
    <circle cx="790" cy="86" r="13" fill="#E8A33D"/><text x="790" y="90">U</text>
    <g stroke="#7A8699" stroke-width="1.6" marker-end="url(#c2m)" fill="none">
      <path d="M620 100 L652 132"/><path d="M675 100 L668 132"/>
      <path d="M735 100 L737 132"/><path d="M790 100 L753 132"/>
    </g>
    <circle cx="660" cy="148" r="16" fill="#1F5C99"/><text x="660" y="152">K</text>
    <circle cx="745" cy="148" r="16" fill="#1F5C99"/><text x="745" y="152">K</text>
    <rect x="655" y="184" width="100" height="26" rx="6" fill="#ECF5EE" stroke="#3E8E5A"/>
    <text x="705" y="201" font-size="11" fill="#2E6E43">多核</text>
    <text x="705" y="230" font-size="11" fill="#4A5568">兼顾并行与开销</text>
  </g>
</svg>
<figcaption>U 表示用户级线程 ULT，K 表示内核级线程 KLT；三种模型体现映射关系与开销的取舍</figcaption>
</figure>

<div class="note">
  <span class="label">提示</span><br>
  现代主流实现（如 Linux pthread、Windows）采用<strong>一对一模型</strong>：每个用户线程对应一个内核线程，既可获得多核并行，又能在某线程阻塞时调度同进程的其他线程。
</div>
</div>

<div class="panel">
<h2 class="sec">进程间通信 IPC · 对比与小结</h2>
<div class="table-wrap">
<table>
<thead><tr><th>方式</th><th>原理</th><th>关键特点</th></tr></thead>
<tbody>
<tr><td><strong>共享存储器系统</strong></td><td>多个进程映射同一块物理内存</td><td>速度最快；必须配合同步互斥保护共享区</td></tr>
<tr><td><strong>消息传递</strong></td><td>直接发给对方，或经信箱/消息队列间接传递</td><td>不需共享内存，封装性好，由内核介入</td></tr>
<tr><td><strong>管道通信</strong></td><td>连接读写进程的共享文件；无名管道、有名 FIFO</td><td>流式字节、单向传输，父子进程常用</td></tr>
<tr><td><strong>客户机—服务器系统</strong></td><td>Socket、RPC / RMI 请求—应答通信</td><td>适合网络环境下的进程通信</td></tr>
<tr><td><strong>信号 / 信号量</strong></td><td>信号异步通知；信号量用于同步互斥</td><td>属于低级通信，信号携带信息量小</td></tr>
</tbody>
</table>
</div>

<div class="trap">
  <span class="label">易错点</span><br>
  ① <strong>阻塞态不能直达执行态</strong>，必须经就绪态重新排队；<strong>就绪态也不能直接进入阻塞态</strong>（只有运行中的进程才会因等待事件而阻塞）。<br>
  ② "共享内存最快"指的是数据传递阶段，但进程仍需用信号量等机制同步，同步开销不能忽略。
</div>
<div class="ok">
  <span class="label">要点</span><br>
  区分进程与线程只需抓两条：<strong>进程是资源分配单位、地址空间独立</strong>；<strong>线程是调度和分派的基本单位、同进程内共享地址空间</strong>。
</div>
</div>
"""

BODIES["ch2-2"] = r"""
<div class="panel">
<h2 class="sec">调度层次与评价指标 · 一图解构</h2>

<figure>
<svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="三级调度层次示意图">
  <defs>
    <marker id="c3sch" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="c3schr" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#C25450"/></marker>
  </defs>
  <rect width="860" height="300" fill="#fff"/>
  <text x="430" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">三级调度：作业进内存、进程上 CPU、挂起对换</text>

  <rect x="34" y="92" width="160" height="60" rx="10" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/>
  <text x="114" y="116" text-anchor="middle" font-size="12.5" font-weight="700" fill="#A96A17">后备队列（外存）</text>
  <text x="114" y="138" text-anchor="middle" font-size="11.5" fill="#7A8699">等待调度的作业</text>

  <rect x="300" y="92" width="180" height="60" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="390" y="116" text-anchor="middle" font-size="12.5" font-weight="700" fill="#16467A">就绪队列（内存）</text>
  <text x="390" y="138" text-anchor="middle" font-size="11.5" fill="#7A8699">已具备运行条件</text>

  <rect x="600" y="92" width="120" height="60" rx="10" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="2"/>
  <text x="660" y="130" text-anchor="middle" font-size="13" font-weight="700" fill="#2E6E43">CPU 执行</text>

  <path d="M194 122 L298 122" stroke="#1F5C99" stroke-width="2" marker-end="url(#c3sch)" fill="none"/>
  <text x="246" y="110" text-anchor="middle" font-size="11" fill="#1F5C99">高级调度（作业调度）</text>
  <path d="M480 122 L598 122" stroke="#1F5C99" stroke-width="2" marker-end="url(#c3sch)" fill="none"/>
  <text x="539" y="110" text-anchor="middle" font-size="11" fill="#1F5C99">低级调度</text>

  <rect x="300" y="220" width="180" height="54" rx="10" fill="#FBEFEF" stroke="#C25450" stroke-width="2"/>
  <text x="390" y="241" text-anchor="middle" font-size="12.5" font-weight="700" fill="#C25450">挂起队列（外存对换区）</text>
  <text x="390" y="261" text-anchor="middle" font-size="11.5" fill="#7A8699">暂不运行的进程映像</text>
  <path d="M340 220 L340 154" stroke="#C25450" stroke-width="2" marker-end="url(#c3schr)" fill="none"/>
  <path d="M440 154 L440 220" stroke="#C25450" stroke-width="2" marker-end="url(#c3schr)" fill="none"/>
  <text x="326" y="186" text-anchor="end" font-size="11" fill="#C25450">激活</text>
  <text x="454" y="186" font-size="11" fill="#C25450">挂起</text>
  <text x="600" y="200" font-size="11.5" fill="#7A8699">中级调度：在内存与外存之间换入换出</text>

  <text x="430" y="292" text-anchor="middle" font-size="12" fill="#7A8699">频率：高级调度最低，中级调度居中，低级调度最高（毫秒级）</text>
</svg>
<figcaption>高级调度决定谁进内存，低级调度决定谁上 CPU，中级调度负责挂起与激活</figcaption>
 <p>高级调度主要用于多道批处理系统；低级调度适用于多道批处理、分时与实时 OS。</p>
</figure>

<div class="def">
  <div class="label">四个评价指标</div>
  <strong>周转时间</strong> = 完成时刻 − 提交时刻；<strong>带权周转时间</strong> = 周转时间 ÷ 服务时间；<strong>等待时间</strong> = 在就绪队列中等待的总时长；<strong>响应时间</strong> = 从用户通过键盘提交请求到系统首次显示出处理结果。此外还关心 CPU 利用率与吞吐量。
</div>
<div class="note">
  <span class="label">提示</span><br>
  带权周转时间必然 ≥ 1，越接近 1 越好；它消除了作业长短差异，比单纯比较周转时间更能体现"短作业被长作业拖累"的程度。
</div>
</div>

<div class="panel">
<h2 class="sec">典型调度算法 · 甘特图对比</h2>
<p>同一组作业 <code>P1(到达 0, 服务 6)</code>、<code>P2(到达 1, 服务 3)</code>、<code>P3(到达 2, 服务 1)</code>，时间片 <code>q=2</code>。三种算法的时间线如下：</p>

<figure>
<svg viewBox="0 0 860 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="FCFS SJF RR 调度甘特图对比">
  <rect width="860" height="330" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">同一组作业在三种算法下的甘特图</text>

  <!-- 时间轴 -->
  <g stroke="#E2E7EE" stroke-width="1">
    <path d="M140 56 L140 288"/><path d="M208 56 L208 288"/><path d="M276 56 L276 288"/>
    <path d="M344 56 L344 288"/><path d="M412 56 L412 288"/><path d="M480 56 L480 288"/>
    <path d="M548 56 L548 288"/><path d="M616 56 L616 288"/><path d="M684 56 L684 288"/>
    <path d="M752 56 L752 288"/><path d="M820 56 L820 288"/>
  </g>
  <g font-size="11" fill="#7A8699" text-anchor="middle">
    <text x="140" y="48">0</text><text x="208" y="48">1</text><text x="276" y="48">2</text>
    <text x="344" y="48">3</text><text x="412" y="48">4</text><text x="480" y="48">5</text>
    <text x="548" y="48">6</text><text x="616" y="48">7</text><text x="684" y="48">8</text>
    <text x="752" y="48">9</text><text x="820" y="48">10</text>
  </g>

  <g font-size="13" font-weight="700" fill="#4A5568">
    <text x="34" y="90">FCFS</text><text x="34" y="170">SJF</text><text x="34" y="250">RR q=2</text>
  </g>
  <g font-size="12.5" font-weight="700" fill="#fff" text-anchor="middle">
    <!-- FCFS: P1 0-6, P2 6-9, P3 9-10 -->
    <rect x="140" y="64" width="408" height="44" rx="4" fill="#1F5C99"/><text x="344" y="92">P1</text>
    <rect x="548" y="64" width="204" height="44" rx="4" fill="#3E8E5A"/><text x="650" y="92">P2</text>
    <rect x="752" y="64" width="68" height="44" rx="4" fill="#E8A33D"/><text x="786" y="92">P3</text>
    <!-- SJF: P1 0-6, P3 6-7, P2 7-10 -->
    <rect x="140" y="144" width="408" height="44" rx="4" fill="#1F5C99"/><text x="344" y="172">P1</text>
    <rect x="548" y="144" width="68" height="44" rx="4" fill="#E8A33D"/><text x="582" y="172">P3</text>
    <rect x="616" y="144" width="204" height="44" rx="4" fill="#3E8E5A"/><text x="718" y="172">P2</text>
    <!-- RR: P1 0-2, P2 2-4, P3 4-5, P1 5-7, P2 7-8, P1 8-10 -->
    <rect x="140" y="224" width="136" height="44" rx="4" fill="#1F5C99"/><text x="208" y="252">P1</text>
    <rect x="276" y="224" width="136" height="44" rx="4" fill="#3E8E5A"/><text x="344" y="252">P2</text>
    <rect x="412" y="224" width="68" height="44" rx="4" fill="#E8A33D"/><text x="446" y="252">P3</text>
    <rect x="480" y="224" width="136" height="44" rx="4" fill="#1F5C99"/><text x="548" y="252">P1</text>
    <rect x="616" y="224" width="68" height="44" rx="4" fill="#3E8E5A"/><text x="650" y="252">P2</text>
    <rect x="684" y="224" width="136" height="44" rx="4" fill="#1F5C99"/><text x="752" y="252">P1</text>
  </g>
  <g font-size="11.5" fill="#C25450" text-anchor="end">
    <text x="820" y="120">平均等待 ≈ 4.00</text>
    <text x="820" y="200">平均等待 ≈ 3.33</text>
    <text x="820" y="280">平均等待 ≈ 3.33</text>
  </g>
  <text x="430" y="310" text-anchor="middle" font-size="11.5" fill="#7A8699">SJF 让短作业 P3 提前完成；RR 通过时间片轮转让各作业交替推进、响应更快</text>
</svg>
<figcaption>FCFS 按到达顺序；SJF 优先短作业；RR 把 CPU 时间切成时间片轮流分配</figcaption>
</figure>

<figure>
<svg viewBox="0 0 860 310" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="多级反馈队列调度示意图">
  <defs>
    <marker id="c3mlfq" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#C25450"/></marker>
    <marker id="c3mlfqu" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#3E8E5A"/></marker>
  </defs>
  <rect width="860" height="310" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">多级反馈队列 MLFQ：优先级递减，时间片递增</text>

  <g font-size="12" font-weight="700" fill="#4A5568">
    <text x="40" y="76">Q1 高优先级</text><text x="40" y="128">Q2</text><text x="40" y="180">Q3</text><text x="40" y="232">Q4 低优先级</text>
  </g>
  <g>
    <rect x="180" y="58" width="380" height="34" rx="7" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
    <text x="370" y="80" text-anchor="middle" font-size="12" fill="#16467A">新进程入队 · 时间片 2ms</text>
    <rect x="180" y="110" width="380" height="34" rx="7" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
    <text x="370" y="132" text-anchor="middle" font-size="12" fill="#16467A">时间片 4ms</text>
    <rect x="180" y="162" width="380" height="34" rx="7" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/>
    <text x="370" y="184" text-anchor="middle" font-size="12" fill="#A96A17">时间片 8ms</text>
    <rect x="180" y="214" width="380" height="34" rx="7" fill="#FBEFEF" stroke="#C25450" stroke-width="2"/>
    <text x="370" y="236" text-anchor="middle" font-size="12" fill="#C25450">时间片用完按 FCFS 运行</text>
  </g>
  <g stroke="#C25450" stroke-width="2" marker-end="url(#c3mlfq)" fill="none">
    <path d="M300 94 L300 108"/><path d="M300 146 L300 160"/><path d="M300 198 L300 212"/>
  </g>
  <text x="312" y="106" font-size="11" fill="#C25450">片用完降级</text>
  <text x="312" y="158" font-size="11" fill="#C25450">片用完降级</text>
  <text x="312" y="210" font-size="11" fill="#C25450">片用完降级</text>

  <path d="M580 75 L676 75" stroke="#3E8E5A" stroke-width="2" marker-end="url(#c3mlfqu)" fill="none"/>
  <path d="M676 130 L676 96" stroke="#3E8E5A" stroke-width="2" marker-end="url(#c3mlfqu)" fill="none"/>
  <rect x="682" y="58" width="140" height="190" rx="10" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="2"/>
  <text x="752" y="92" text-anchor="middle" font-size="13" font-weight="700" fill="#2E6E43">CPU</text>
  <text x="752" y="120" text-anchor="middle" font-size="11" fill="#4A5568">总是先服务</text>
  <text x="752" y="140" text-anchor="middle" font-size="11" fill="#4A5568">最高级非空队列</text>
  <text x="752" y="174" text-anchor="middle" font-size="11.5" fill="#3E8E5A">I/O 阻塞后</text>
  <text x="752" y="194" text-anchor="middle" font-size="11.5" fill="#3E8E5A">可提升回上级</text>
  <text x="752" y="222" text-anchor="middle" font-size="11" fill="#7A8699">照顾交互任务</text>

  <text x="430" y="290" text-anchor="middle" font-size="12" fill="#7A8699">短作业在高优先级队列快速完成；长作业逐级下沉；交互任务因 I/O 频繁而被提升，响应好</text>
</svg>
<figcaption>多级反馈队列用"降级 + 提升"动态区分短作业、长作业与交互式作业</figcaption>
</figure>

<div class="table-wrap">
<table>
<thead><tr><th>算法</th><th>是否抢占</th><th>核心优点</th><th>主要缺点</th></tr></thead>
<tbody>
<tr><td><strong>FCFS</strong></td><td>非抢占</td><td>公平简单、利于长作业</td><td>短作业等待久，平均等待长</td></tr>
<tr><td><strong>SJF / SRTN</strong></td><td>非抢占 / 抢占</td><td>平均等待时间最短</td><td>需预知服务时间，长作业易饥饿</td></tr>
<tr><td><strong>RR</strong></td><td>抢占</td><td>响应快、公平</td><td>片过大退化为 FCFS，过小切换频繁</td></tr>
<tr><td><strong>优先级</strong></td><td>可抢占 / 非抢占</td><td>区分轻重缓急</td><td>低优先级饥饿，可用老化缓解</td></tr>
<tr><td><strong>HRRN</strong></td><td>非抢占</td><td>响应比随等待增长，兼顾长短</td><td>每次调度需计算响应比，开销较大</td></tr>
<tr><td><strong>MLFQ</strong></td><td>抢占</td><td>综合性能最好，自适应</td><td>参数多、实现复杂</td></tr>
</tbody>
</table>
</div>
</div>

<div class="panel">
<h2 class="sec">上下文切换 · 小结与易错点</h2>
<ol class="steps">
  <li>保存当前进程的 CPU 现场（程序计数器、寄存器等）到其 PCB。</li>
  <li>更新该进程的 PCB 状态（如由执行态改为就绪态或阻塞态）。</li>
  <li>调度程序从就绪队列选中下一个进程，更新其状态为执行态。</li>
  <li>从新进程 PCB 恢复寄存器与地址空间，装入程序计数器开始执行。</li>
</ol>
<div class="warn">
  <span class="label">注意</span><br>
  上下文切换本身是<strong>纯开销</strong>：切换期间 CPU 不执行任何用户工作。因此时间片过小、线程过多都会因频繁切换而降低系统有效吞吐。
</div>
<div class="trap">
  <span class="label">易错点</span><br>
  ① HRRN 是<strong>非抢占式</strong>算法，不能因为"响应比动态变化"就误判为抢占。<br>
  ② "SJF 平均等待最短"是在<strong>所有作业同时到达</strong>的前提下才严格成立；作业陆续到达时抢占版 SRTN 更优。<br>
  ③ 高响应比 = (等待时间 + 服务时间) ÷ 服务时间，等待越久响应比越高，所以 HRRN 不会饥饿。
</div>
</div>
"""
