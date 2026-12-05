# -*- coding: utf-8 -*-
"""ch1-4 / ch2-1 / ch2-2 实现页正文（Linux / Windows / HarmonyOS / Android / macOS 真实机制）。"""

BODIES = {}

BODIES["ch1-4"] = r"""
<div class="panel">
<h2 class="sec">操作系统结构、引导与虚拟机 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · 宏内核、可加载模块与引导链</h3>
<p>Linux 是典型的<strong>宏内核</strong>：进程调度、内存管理、文件系统、网络协议栈与设备驱动绝大部分运行在内核态，系统调用直接进入内核完成服务，因此路径短、效率高。同时 Linux 支持<strong>可加载内核模块（LKM）</strong>，驱动和文件系统可在运行时用 <code>insmod</code> / <code>modprobe</code> 载入，兼顾了一定灵活性。</p>
<p>引导链为：固件（BIOS/UEFI）→ <strong>GRUB2</strong> 读取配置并加载内核映像 <code>vmlinuz</code> 与 initramfs → 内核解压、接管硬件、挂载根文件系统 → 执行 PID 1 的 <code>systemd</code> → 按 target 启动各项服务。GRUB2 配置文件由 <code>grub2-mkconfig</code> 生成，RHEL 系位于 <code>/boot/grub2/grub.cfg</code>，Debian/Ubuntu 系位于 <code>/boot/grub/grub.cfg</code>。</p>
<pre><code><span class="cm"># 观察内核版本、初始化进程与已加载模块</span>
uname -r
ps -p 1 -o comm=                       <span class="cm"># 通常输出 systemd</span>
lsmod | grep kvm                       <span class="cm"># 查看虚拟化相关内核模块</span>
<span class="cm"># RHEL 系重新生成 GRUB2 引导配置</span>
grub2-mkconfig -o /boot/grub2/grub.cfg</code></pre>
<div class="note">
  <span class="label">对照</span><br>
  Linux 用模块机制弥补宏内核"庞大、耦合紧"的不足；微内核（如 MINIX 3、seL4）则把文件系统和驱动移出内核、作为用户态服务器，靠 IPC 通信换取更高的可靠性与可扩展性。
</div>

<h3 class="sub">Linux · KVM 与 QEMU</h3>
<p><strong>KVM（Kernel-based Virtual Machine）</strong>作为内核模块 <code>kvm.ko</code> 与 <code>kvm-intel.ko</code> / <code>kvm-amd.ko</code> 提供硬件虚拟化能力，通过设备节点 <code>/dev/kvm</code> 把虚拟机监控接口暴露给用户态。QEMU 负责设备模拟，配合 <code>-enable-kvm</code> 时由 CPU 的硬件虚拟化扩展（Intel VT-x / AMD-V）直接执行客户机代码，性能接近裸机。由于 VMM 能力内建在内核中、直接依托硬件，这类方案常按<strong>类型 1</strong>讨论。</p>
<pre><code><span class="cm"># 确认 KVM 模块已加载，并启动一台客户机</span>
lsmod | grep '^kvm'        <span class="cm"># kvm / kvm_intel 或 kvm_amd</span>
qemu-system-x86_64 -enable-kvm -m 2048 \
  -drive file=disk.qcow2,format=qcow2</code></pre>

<h3 class="sub">Windows · 混合内核、BCD 引导与 Hyper-V</h3>
<p>Windows NT 内核常被称为<strong>混合内核</strong>：执行体（对象管理、内存管理、进程线程管理等）运行在内核态，同时保留微内核式的调度与中断设计；核心映像为 <code>ntoskrnl.exe</code>。引导时 UEFI 固件加载 Windows Boot Manager（<code>bootmgfw.efi</code>），读取 <strong>BCD（Boot Configuration Data）</strong>，再由 <code>winload.efi</code> 加载内核与驱动，最后启动会话管理器并进入登录界面。BCD 可用 <code>bcdedit</code> 查询与修改，系统引导文件可用 <code>bcdboot</code> 重建。</p>
<pre><code><span class="cm">:: 查看引导配置并重建系统引导文件（管理员权限的 cmd）</span>
bcdedit /enum all
bcdboot C:\Windows</code></pre>
<p><strong>Hyper-V</strong> 是微软的<strong>类型 1</strong> 虚拟机管理程序：它直接运行在物理硬件之上，Windows 自身作为特权"根分区"运行，客户机各自运行在独立分区中，因此不依赖某个宿主 OS 来提供调度。启用后可用 PowerShell 的 Hyper-V cmdlet 管理虚拟机。</p>
<pre><code><span class="cm"># 以管理员身份运行 PowerShell</span>
bcdedit /set hypervisorlaunchtype auto
Get-VM | Select-Object Name, State
New-VM -Name lab -MemoryStartupBytes 2GB -NewVHDPath C:\lab.vhdx -NewVHDSizeBytes 20GB</code></pre>
<div class="trap">
  <span class="label">易错点</span><br>
  Hyper-V 虽是通过 Windows 功能开启的，但它属于<strong>类型 1</strong>（VMM 直接在硬件上）；VMware Workstation、VirtualBox 属于<strong>类型 2</strong>（VMM 是宿主 OS 上的一个应用程序）。判别依据始终是 VMM 下方是否存在完整宿主操作系统。
</div>

<h3 class="sub">HarmonyOS · 多内核架构与服务化结构</h3>
<p>OpenHarmony 采用<strong>多内核</strong>设计：轻量系统（内存为百 KB 级）用无 MMU 的 <strong>LiteOS-M</strong>，小型系统用带 MMU、支持进程隔离的 <strong>LiteOS-A</strong>，标准系统（内存百 MB 级以上）则基于 <strong>Linux 内核</strong>。内核抽象层 KAL 向上统一提供 POSIX 等接口，使同一套系统服务能运行在不同内核之上，这正是"内核虽可替换、上层结构保持稳定"的分层思想。</p>
<p>内核之上是<strong>系统服务层</strong>：系统能力以 System Ability（系统服务）形式注册到 SAMgr（系统能力管理器），应用通过分布式软总线调用本地或远端设备的能力，从而把"多机"组织成一台"超级终端"。引导方式随形态而异：标准系统通常由 U-Boot 加载 Linux 内核，再启动 init 与系统服务；轻量设备则在上电后由片内 ROM 代码把镜像搬到 RAM 并直接跳转到入口，没有复杂的引导装载器。</p>
<div class="note">
  <span class="label">对照</span><br>
  Linux 是单一宏内核映像加可加载模块；HarmonyOS 用 KAL 把宏内核（Linux）与实时内核（LiteOS）统一到同一套框架下。两者都追求"上层接口稳定"，但实现途径不同：Linux 靠模块 ABI，HarmonyOS 靠内核抽象层与系统服务。
</div>

<h3 class="sub">Android · Linux 内核之上的分层结构</h3>
<p>Android 自底向上分为：<strong>Linux 内核</strong>（进程、内存、驱动、Binder 驱动）→ <strong>HAL 硬件抽象层</strong>（HIDL/AIDL 接口）→ <strong>Android Runtime（ART）</strong>与原生库 → <strong>Java/Kotlin 框架层</strong> → 应用层。新版引入 GKI（通用内核映像）以减少内核碎片化。它沿用 Linux 的宏内核结构，但通过 HAL 把厂商驱动放在用户态实现，体现了"内核最小化、接口稳定化"的思路。</p>
<p>引导链为：Boot ROM → 引导装载器 → <code>boot</code> 分区中的内核与 ramdisk（新版把 ramdisk 拆到 <code>init_boot</code> / <code>vendor_boot</code>）→ 第一个用户态进程 <code>init</code> → 由 <strong>Zygote</strong> 孵化 <code>system_server</code> 与各应用进程。虚拟化方面，Android 12 起提供 <strong>AVF（Android Virtualization Framework）</strong>，以 crosvm 作为 VMM、依托 KVM 运行保护虚拟机（pVM），用于隔离敏感代码。</p>
<div class="note">
  <span class="label">要点</span><br>
  Android 与 HarmonyOS 都建立在 Linux 内核之上，差别在上方：Android 以 ART 运行时 + 应用框架为主体，HarmonyOS 以系统能力管理器 + 分布式软总线为主体。
</div>

<h3 class="sub">macOS · XNU 混合内核与 launchd</h3>
<p>macOS 的内核是 <strong>XNU</strong>，典型的<strong>混合内核</strong>：底层 Mach 提供线程、IPC（Mach 端口与消息）、虚拟内存和调度，上层 BSD 提供进程模型、POSIX 接口、文件系统与网络协议栈，两部分在同一内核地址空间内以函数调用通信，而非微内核的跨进程 IPC。设备驱动由 IOKit 框架管理，部分驱动可通过 DriverKit 移到用户态。</p>
<p>引导链为：UEFI 固件 → <code>boot.efi</code> → 加载内核与驱动 → PID 1 的 <code>launchd</code> 读取配置文件，按 <code>launchd.plist</code> 启动系统守护进程与用户代理。虚拟化方面，macOS 提供 <strong>Hypervisor.framework</strong>，让用户态程序直接使用硬件虚拟化扩展而不必编写内核扩展；<strong>Virtualization.framework</strong> 在其上进一步提供设备模拟和完整的虚拟机管理接口。</p>
</div>
"""

BODIES["ch2-1"] = r"""
<div class="panel">
<h2 class="sec">进程与线程 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · fork / clone / exec 与 task_struct</h3>
<p>Linux 用统一的 <code>struct task_struct</code>（定义于内核源码 <code>include/linux/sched.h</code>）描述进程和线程，其中保存状态、优先级、地址空间指针、打开的文件与调度信息。<code>fork()</code> 通过<strong>写时复制（COW）</strong>创建子进程，初期父子共享页面、写入时才复制；<code>clone()</code> 带 <code>CLONE_VM | CLONE_FS | CLONE_FILES | CLONE_SIGHAND</code> 等标志时创建共享地址空间的线程；<code>execve()</code> 用新程序映像替换当前进程的用户空间，不改进程 ID。</p>
<pre><code><span class="cm"># 观察进程、线程与进程树</span>
ps -eLf | head                          <span class="cm"># -L 列出线程（LWP）</span>
ps -T -p 1234                           <span class="cm"># 查看指定进程的各线程</span>
pstree -p                               <span class="cm"># 按树形显示父子进程关系</span>
cat /proc/self/status | grep -E 'Name|Threads|Pid'
ls /proc/self/task                      <span class="cm"># 该进程的各线程 ID</span></code></pre>
<div class="note">
  <span class="label">要点</span><br>
  Linux 不严格区分"进程"与"线程"：<strong>是否算线程取决于 clone 共享了哪些资源</strong>。共享地址空间的就是同一进程内的线程，否则是独立进程。这也是 Linux 线程切换开销小的原因。
</div>

<h3 class="sub">Windows · CreateProcess、线程与纤程</h3>
<p>Win32 用 <code>CreateProcess</code> 创建新进程及其初始线程，用 <code>CreateThread</code> 在已有进程内追加线程；一个进程至少有一个主线程，各线程共享进程地址空间与内核对象句柄表，各自拥有栈与寄存器现场。此外 Windows 还提供<strong>纤程（Fiber）</strong>：<code>CreateFiber</code>、<code>ConvertThreadToFiber</code>、<code>SwitchToFiber</code> 由应用在用户态自行调度，内核不可见，正对应"用户级线程"模型。日常可用 <code>tasklist</code> 与 PowerShell 的 <code>Get-Process</code> 查询进程及其线程。</p>
<pre><code><span class="cm">:: cmd：列出进程，并按映像名过滤</span>
tasklist
tasklist /FI "IMAGENAME eq notepad.exe"
tasklist /V
<span class="cm"># PowerShell：启动进程并查看其线程集合</span>
Start-Process notepad.exe
Get-Process -Name notepad | Select-Object Id, ProcessName, Threads
Get-Process -Name notepad | Select-Object -ExpandProperty Threads</code></pre>
<div class="trap">
  <span class="label">易错点</span><br>
  <code>CreateProcess</code> 创建的是<strong>进程</strong>（含一个主线程），<code>CreateThread</code> 才是在进程内增线程；纤程的调度由应用自己负责，一个纤程阻塞会阻塞其所在线程，不能自动利用多核。
</div>

<h3 class="sub">HarmonyOS · LiteOS 任务与任务控制块</h3>
<p>在轻量系统（LiteOS-M）中，执行流称为<strong>任务（Task）</strong>，由任务控制块描述，<code>LOS_TaskCreate</code> 创建任务并分配独立栈，<code>LOS_TaskDelay</code> 使任务阻塞若干 tick 并触发重新调度。任务优先级数值<strong>越小越高</strong>（0 为最高），初始化参数 <code>TSK_INIT_PARAM_S</code> 指定入口函数、栈大小、优先级和名称。任务切换时，内核把当前任务的寄存器现场保存到其栈和任务控制块，再恢复下一个任务的现场。</p>
<p>标准系统基于 OpenHarmony 的 Linux 内核，用户态同样使用 pthread 创建线程；LiteOS-A 则在带 MMU 的环境中以进程承载任务、提供地址空间隔离。三种形态的任务最终都对应各自控制块中的现场信息。</p>
<div class="note">
  <span class="label">对照</span><br>
  Linux 的 <code>fork/clone</code>、Windows 的 <code>CreateProcess/CreateThread</code>、LiteOS 的 <code>LOS_TaskCreate</code> 都是"创建执行实体"这一抽象在不同系统中的落地；三者都把现场信息保存在各自的控制块中（task_struct / EPROCESS+ETHREAD / 任务控制块）。
</div>

<h3 class="sub">Android · Zygote 分叉与应用进程</h3>
<p>Android 以<strong>Linux 进程</strong>作为应用隔离边界：安装时系统为每个应用分配唯一的 Linux UID，每个应用进程在自己的沙箱中运行，无权访问其他应用的数据。所有应用进程都由 <strong>Zygote</strong> 通过 <code>fork</code> 孵化，借助写时复制共享已经预加载的运行时和框架代码，因此既快速又保持隔离。</p>
<p>每个应用进程有一个<strong>主线程（UI 线程）</strong>，默认负责组件生命周期与界面绘制；耗时工作应交由 <code>Thread</code>、<code>HandlerThread</code>、线程池或 Kotlin 协程，它们最终都映射为 Linux 线程。跨进程通信使用 <strong>Binder</strong>，由内核中的 Binder 驱动中转。运行时方面，每个应用进程内运行一个 <strong>ART</strong> 实例（取代早期的 Dalvik），安装时把字节码编译为机器码，运行时配合 JIT 与垃圾回收。进程被 lmkd 回收后，组件会在下次需要时由 Zygote 重新分叉出来。</p>

<h3 class="sub">macOS · Mach 任务、线程与 GCD</h3>
<p>XNU 中，BSD 的"进程"对应 Mach 的 <strong>task（任务）</strong>：一个 task 拥有独立的虚拟地址空间和端口权限，task 内部包含一个或多个 <strong>thread（线程）</strong>，线程才是真正被调度和拥有寄存器现场的对象。用户可用 pthread 或 <code>NSThread</code> 创建线程，也可用 <code>fork</code> / <code>exec</code> 或 <code>posix_spawn</code> 创建新进程；Mach 端口（<code>mach_port_t</code>）与 Mach 消息构成进程间通信的基础。</p>
<p><strong>GCD（Grand Central Dispatch，libdispatch）</strong>把任务以 block 形式提交到串行或并发队列，由系统维护的工作队列线程池执行，开发者不必直接管理线程。AppKit 应用的主线程运行事件循环，耗时操作应派发到其他队列；若新线程属于另一个 task，内核切换现场时还要通过 pmap 切换地址空间。</p>
<div class="note">
  <span class="label">对照</span><br>
  Android 与 macOS 的"进程"最终都是内核级对象（Linux task_struct / Mach task），ART 虚拟机和 GCD 都只是用户态的执行组织方式；线程在三个系统中都是调度实体，纤程与协程则是用户态调度，内核不可见。
</div>
</div>
"""

BODIES["ch2-2"] = r"""
<div class="panel">
<h2 class="sec">CPU 调度与上下文切换 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · CFS 完全公平调度器</h3>
<p>Linux 对普通进程的默认调度类是 <strong>CFS（Completely Fair Scheduler）</strong>。它用<strong>虚拟运行时间 vruntime</strong> 衡量一个任务"应得"的 CPU 时间：任务运行越久 vruntime 增长越多，调度器用红黑树（就绪队列 <code>cfs_rq</code> 的 <code>tasks_timeline</code>）按 vruntime 排序，每次取最左叶子即 vruntime 最小的任务运行，从而实现近似"完全公平"。</p>
<p><code>nice</code> 值（−20 到 19）映射为权重：值越小权重越大，vruntime 增长越慢，任务获得的 CPU 份额越多，近似关系为 <code>vruntime += 实际运行时间 × NICE_0_LOAD / 权重</code>。实时调度类（<code>SCHED_FIFO</code> / <code>SCHED_RR</code>）和 deadline 调度类优先级高于 CFS。调度主入口是 <code>__schedule()</code>，真正的现场切换由 <code>context_switch()</code> 完成，其中包含地址空间切换 <code>switch_mm()</code> 与寄存器切换 <code>switch_to()</code>。</p>
<pre><code><span class="cm"># 调整普通任务的权重 / 策略，并观察调度统计</span>
nice -n 10 ./app                 <span class="cm"># nice 值增大，权重降低</span>
renice -n -5 -p 1234             <span class="cm"># 提高已有进程优先级</span>
chrt -f 50 ./app                 <span class="cm"># 设为 SCHED_FIFO 实时策略</span>
taskset -c 0,1 ./app             <span class="cm"># 绑定到指定 CPU 核</span>
cat /proc/self/sched             <span class="cm"># 查看 vruntime 等调度统计</span></code></pre>
<div class="note">
  <span class="label">要点</span><br>
  CFS 的红黑树最左节点总是 vruntime 最小的任务，这等价于"优先补偿欠账最多的任务"，是教材中"虚拟时间 / 公平调度"思想在现代内核里的真实落地。
</div>
<div class="trap">
  <span class="label">易错点</span><br>
  <code>nice</code> 只改变<strong>普通（CFS）任务</strong>的权重，不能提高实时任务的调度优先级；需要实时策略应使用 <code>chrt</code>。提升优先级（负 nice）通常需要相应权限。
</div>

<h3 class="sub">Windows · 优先级驱动的抢占调度</h3>
<p>Windows 以<strong>线程</strong>为调度单位，设置 0～31 共 32 个优先级：16～31 为实时级，0～15 为普通级。进程的优先级类（idle / normal / high / realtime）决定基准，线程相对优先级在其范围内调整。就绪线程按优先级排队，高优先级可抢占低优先级；同优先级队列内按时间片（quantum）轮转，时间片用完则降低动态优先级。为避免饥饿，等待事件完成的线程会获得<strong>优先级提升（priority boost）</strong>。</p>
<pre><code><span class="cm">:: cmd：查看进程的优先级（Priority 列）与线程数</span>
tasklist /V
wmic process get Name,ProcessId,Priority,ThreadCount
<span class="cm">:: 修改优先级类：128 即 HIGH_PRIORITY_CLASS</span>
wmic process where "name='notepad.exe'" call setpriority 128
<span class="cm"># PowerShell：查看与调整优先级类</span>
Get-Process | Sort-Object CPU -Descending | Select-Object -First 10 ProcessName, Id, PriorityClass
(Get-Process -Name notepad).PriorityClass = 'High'</code></pre>
<div class="note">
  <span class="label">对照</span><br>
  进程优先级类给的是"基准"，真正被调度的是线程；纤程由应用自己调度、内核完全不可见。这套设计同时体现了"优先级调度 + 时间片轮转 + 老化防饥饿"三项教材机制。
</div>

<h3 class="sub">HarmonyOS · LiteOS 的抢占与时间片轮转</h3>
<p>LiteOS 采用<strong>基于优先级的抢占式调度</strong>：一旦有更高优先级任务进入就绪态，当前任务立即被抢占；同优先级任务之间按<strong>时间片轮转</strong>共享 CPU。任务可通过 <code>LOS_TaskDelay</code> 主动阻塞让出 CPU，通过 <code>LOS_TaskYield</code> 主动让出时间片，也可用 <code>LOS_TaskPrioSet</code> 动态调整优先级——这正是教材"抢占 + RR + 动态优先级"的实时系统实现。切换时内核把当前任务的寄存器现场保存到其栈/任务控制块，再恢复下一个任务的现场，该过程本身是纯开销。</p>
<div class="trap">
  <span class="label">易错点</span><br>
  LiteOS 优先级是<strong>数值越小越高</strong>（0 最高），与 Windows"数值越大优先级越高"相反；而 Linux 的 <code>nice</code> 又是"值越小权重越大"。三个系统的口径必须分开记忆。
</div>

<h3 class="sub">Android · CFS 之上的优先级与 cgroup 分组</h3>
<p>Android 的线程调度直接沿用 Linux 的 <strong>CFS</strong>：普通应用线程以 <code>SCHED_OTHER</code> 策略运行，由 vruntime 决定先后顺序。Framework 通过 <code>Process.setThreadPriority()</code> 把 Android 的优先级常量（如 <code>THREAD_PRIORITY_URGENT_AUDIO</code> 对应很小的 nice 值）映射为线程的 nice 值，从而改变 CFS 权重，让音频、UI 等时延敏感线程获得更多 CPU 份额。</p>
<p>除 nice 外，Android 还用 <strong>cgroup</strong> 做分组资源控制：按进程前后台状态把应用放入 cpuset 子系统下的 <code>top-app</code>、<code>foreground</code>、<code>background</code>、<code>system-background</code> 等分组，限制可用 CPU 核并影响调度；ActivityManager 维护进程的 adj 分级与 <code>oom_score_adj</code>，供 lmkd 在内存紧张时按重要性回收进程。在大小写核架构上，系统采用 <strong>EAS（能量感知调度）</strong>与 util clamp，把前台线程导向性能核、后台任务导向能效核。</p>
<div class="note">
  <span class="label">要点</span><br>
  "UI 线程"并不是一套独立的 Android 调度器，而是被赋予更高 nice 值和更有利的 cgroup 分组的 Linux 线程；真正做选择的是内核 CFS。
</div>

<h3 class="sub">macOS · XNU 的 128 级优先级与 QoS</h3>
<p>XNU 内部把线程优先级划分为 <strong>0～127 共 128 级</strong>（0 最低、127 最高），并分为实时、内核、分时（timeshare）和 idle 四个区间：96～127 为实时线程，分时线程的优先级会随 CPU 使用而衰减、空闲后恢复，以此兼顾交互响应与公平。调度器按优先级从高到低挑选可运行线程，同级之间按时间片轮转，高优先级线程可抢占低优先级线程。</p>
<p>GCD 的 <strong>QoS（Quality of Service）</strong>等级 <code>USER_INTERACTIVE</code>、<code>USER_INITIATED</code>、<code>DEFAULT</code>、<code>UTILITY</code>、<code>BACKGROUND</code> 会映射到这些优先级区间；当高 QoS 线程因 Mach 消息等待低 QoS 服务时，内核通过 turnstile 临时提升对方 QoS，避免<strong>优先级反转</strong>。硬实时需求可用 <code>thread_policy_set</code> 设置 <code>THREAD_TIME_CONSTRAINT_POLICY</code>，声明周期与截止时间。上下文切换时，XNU 保存当前线程的寄存器现场与栈指针并恢复下一线程；若二者属于不同 task，还需切换 pmap 地址空间，切换本身是纯开销。</p>
<div class="trap">
  <span class="label">易错点</span><br>
  Windows 数值越大优先级越高（0～31），XNU 也是数值越大越高（0～127），但 LiteOS 是数值越小越高；Linux 的 nice 值越大则权重越低。教材对照题必须先看清"数值方向"再判断。
</div>
</div>
"""
