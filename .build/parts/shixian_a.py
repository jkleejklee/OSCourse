# -*- coding: utf-8 -*-
"""第一章 ch1-1 / ch1-2 / ch1-3 真实系统实现页正文（HTML 片段）。"""

BODIES = {}

BODIES["ch1-1"] = r"""
<div class="panel">
<h2 class="sec">基本特征 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · CFS 调度、抢占与虚拟内存</h3>
<p>Linux 把"并发"落地为<strong>多道程序驻留内存 + 抢占式调度</strong>：多个进程的虚拟地址空间同时存在，由 CFS（完全公平调度器，源码位于 <code>kernel/sched/fair.c</code>）按虚拟运行时间 <code>vruntime</code> 在红黑树中挑选下一个任务，<code>pick_next_task_fair()</code> 即为选中函数。开启 <code>CONFIG_PREEMPT</code> 后内核态也可被抢占；SMP 系统上多核带来真正的并行。</p>
<p>"虚拟"则由 MMU 与页表实现：每个进程看到独立的虚拟地址空间，访问未映射的页会触发缺页异常，由 <code>handle_mm_fault()</code> 处理。用户程序只需操作虚拟地址，物理页的分配对它是透明的。</p>
<pre><code><span class="cm"># 并发的物理基础与运行态观察</span>
nproc                       <span class="cm"># 在线 CPU 个数</span>
cat /proc/loadavg           <span class="cm"># 1/5/15 分钟平均负载</span>
ps -eo pid,ni,pri,comm | head  <span class="cm"># 查看 nice 值与优先级</span>

<span class="cm"># 虚拟内存：查看当前进程的映射区间（代码段、堆、栈、共享库）</span>
cat /proc/self/maps | head -n 12

<span class="cm"># 调整静态优先级：nice 值越大越"谦让"，范围是 -20 ~ 19</span>
renice -n 5 -p $$</code></pre>
<div class="note">对照：并发对应 CFS 的时间片轮转与抢占；虚拟对应页表与按需调页。多核并行不等于并发：单核上靠调度实现并发，多核上才可能同时执行。可进一步用 <code>taskset -pc</code> 观察进程与 CPU 的绑定关系。</div>

<h3 class="sub">Windows · 优先级驱动抢占与独立地址空间</h3>
<p>Windows 内核调度器使用 <strong>32 级优先级（0~31）</strong>：0~15 为普通动态优先级，16~31 为实时静态优先级；高优先级线程可抢占低优先级线程。每个进程拥有独立的虚拟地址空间，32 位 x86 默认划分 2 GB 用户态 / 2 GB 内核态，64 位则提供大得多的用户空间；<code>Working Set</code>（工作集）记录进程当前驻留内存的页面集合。</p>
<pre><code><span class="cm"># 查看处理器与内存概况</span>
systeminfo

<span class="cm"># 列出当前进程</span>
tasklist

<span class="cm"># 查看 CPU 核心数与逻辑处理器数</span>
wmic cpu get NumberOfCores,NumberOfLogicalProcessors

<span class="cm"># PowerShell：观察进程优先级类（Normal / High / RealTime 等）</span>
Get-Process | Select-Object -First 10 Name, Id, PriorityClass</code></pre>
<div class="note">接口：进程地址空间可用 <code>VirtualAlloc</code> / <code>VirtualFree</code> 完成预留与提交，用 <code>VirtualQuery</code> 查询某段地址的状态；这些接口返回的都是虚拟地址，物理内存的换入换出由内存管理器完成。</div>

<h3 class="sub">HarmonyOS · 实时抢占与轻量内存管理</h3>
<p>面向 IoT 的 <strong>LiteOS-M</strong> 是抢占式实时内核：任务按优先级调度（数值越小优先级越高），同优先级任务可按时间片轮转，高优先级任务就绪后立即抢占当前任务。它通常不带 MMU，应用与内核常处于同一地址空间，因此采用静态内存池 <code>LOS_MemInit</code> / <code>LOS_MemAlloc</code> 获得确定的分配时间。带 MMU 的 LiteOS-A / 标准系统则支持进程隔离与虚拟内存。</p>
<div class="trap">易错点：优先级方向相反。Linux 的 <code>nice</code> 值越大优先级越低；Windows 线程优先级 0~31 数值越大越高；LiteOS-M 任务优先级数值越小越高。三者口径不同，做跨平台对照时切勿混淆。</div>

<h3 class="sub">Android · Linux 内核上的多进程并发与虚拟内存</h3>
<p>Android 以 Linux 内核为底座，"并发"与"虚拟"的机制与 Linux 一脉相承：每个应用运行在独立的 Linux 进程中，拥有由 MMU 页表隔离的虚拟地址空间；进程内的 Java/Kotlin 线程最终映射为内核线程（pthread），由 CFS 统一调度并支持抢占。应用进程由 Zygote 进程 <code>fork()</code> 产生，与父进程以写时复制（COW）方式共享只读的系统库与运行时代码页，既加快启动又节省内存。</p>
<p>在 ART（Android Runtime）层，应用代码由虚拟机解释或执行机器码，其线程依托底层 Linux 线程运行。内存紧张时由用户态守护进程 <code>lmkd</code> 依据进程的 <code>oom_score_adj</code> 回收低优先级进程，zRAM 压缩交换则把不常用页面压缩后换出，这些都是"虚拟内存按需调页"思想在移动设备上的落地。</p>
<div class="note">对照：Android 的并发最终仍由内核调度器完成，ART 只负责应用语义层的执行；虚拟地址的隔离与换页则由 Linux 内存管理统一负责，应用看到的是连续且私有的地址空间。</div>

<h3 class="sub">macOS · XNU 的线程调度与压缩虚拟内存</h3>
<p>macOS 的 XNU 是 Mach 与 BSD 结合的混合内核。并发由 Mach 线程调度器实现，线程是调度实体，支持抢占与多核 SMP；系统层面通过 GCD（Grand Central Dispatch）把任务提交到全局或私有并发队列，由内核管理的线程池自动映射到工作线程，开发者无需手工维护大量线程。</p>
<p>虚拟内存方面，每个 64 位进程拥有独立的地址空间，由 Mach VM 子系统与 MMU 页表负责映射和隔离，缺页时按需调页；系统库通过 dyld 共享缓存映射以供多个进程共享，写时复制用于 fork 后的页面共享。自 OS X Mavericks 起，内存紧张时 XNU 先把冷页面压缩后留在内存中（Compressed Memory），仍不足时才换出到磁盘，比传统交换显著减少了 I/O 开销。</p>
</div>
"""

BODIES["ch1-2"] = r"""
<div class="panel">
<h2 class="sec">发展与分类 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · 多道批处理与分时的现代形态</h3>
<p>现代 Linux 同时继承了<strong>多道批处理</strong>与<strong>分时</strong>两条脉络：多个作业以进程形式同时驻留内存，共享 CPU 与 I/O；CFS 按 <code>vruntime</code> 公平地轮流分配 CPU 时间，用户因此获得"独占机器"的交互体验。批量任务可通过 cgroup v2 的 <code>cpu.max</code> 限制配额，模拟早期批处理"成批、限流"的运行方式。</p>
<pre><code><span class="cm"># 查看当前调度策略：SCHED_OTHER 即 CFS 分时调度</span>
chrt -p $$

<span class="cm"># 调度统计（需内核开启相应配置）</span>
cat /proc/self/schedstat

<span class="cm"># cgroup v2 的 CPU 配额（若已挂载）；格式：配额 周期（微秒）</span>
cat /sys/fs/cgroup/cpu.max

<span class="cm"># 观察系统中各进程的状态：R 运行、S 睡眠、D 不可中断睡眠</span>
ps -eo pid,stat,pri,ni,comm | head -n 20</code></pre>
<div class="note">要点：CFS 采用<strong>完全公平</strong>而非严格时限，所以普通 Linux 进程不等于实时任务；需要硬时限时使用 <code>SCHED_FIFO</code> / <code>SCHED_RR</code> 实时调度策略（由 <code>chrt -f</code> / <code>chrt -r</code> 设置，通常需要相应权限）。</div>

<h3 class="sub">Windows · 优先级驱动的分时调度</h3>
<p>Windows 采用<strong>优先级驱动的可抢占调度</strong>，把分时与优先级结合：交互型线程获得较短时间片与较高的动态优先级提升，后台批处理线程优先级较低。普通优先级类包括 <code>IDLE_PRIORITY_CLASS</code>、<code>BELOW_NORMAL_PRIORITY_CLASS</code>、<code>NORMAL_PRIORITY_CLASS</code>、<code>ABOVE_NORMAL_PRIORITY_CLASS</code>、<code>HIGH_PRIORITY_CLASS</code>，另有 <code>REALTIME_PRIORITY_CLASS</code> 用于实时范围（16~31）。</p>
<pre><code><span class="cm"># PowerShell：查看进程的优先级类</span>
Get-Process | Select-Object -First 10 Name, Id, PriorityClass

<span class="cm"># 以高于正常的优先级类启动记事本</span>
Start-Process notepad -PriorityClass AboveNormal

<span class="cm"># cmd：按进程名查看优先级数值</span>
wmic process where name="notepad.exe" get ProcessId, Priority</code></pre>
<div class="trap">易错点：设置 <code>REALTIME_PRIORITY_CLASS</code> 后线程优先级落入 16~31，普通系统线程无法抢占它；若该线程陷入死循环，可能导致系统失去响应。这正是"实时性"与"交互公平性"之间的取舍。</div>

<h3 class="sub">HarmonyOS · 抢占式实时调度</h3>
<p>面向实时场景的 <strong>LiteOS-M</strong> 以"及时响应外部事件"为设计目标：高优先级任务就绪后立刻抢占；同级任务按时间片轮转；中断可以打断任务，且中断处理完成后才回到被抢占的任务。开发者可通过动态调整优先级与主动让出 CPU，控制任务间的分时比例。</p>
<div class="note">对照：分时分的是"等待时间"，目的是交互公平；实时保证的是"响应时限"，目的是确定性。LiteOS-M 的抢占调度保证高优先级任务的响应延迟上界，但不会像分时系统那样追求所有任务的公平份额。</div>

<h3 class="sub">Android · 分时调度与后台限流</h3>
<p>Android 的普通线程沿用 Linux 的 CFS 分时机制，按虚拟运行时间公平分享 CPU；交互线程因休眠唤醒而获得更好的响应性。对时延敏感的音频、图形合成等线程可使用 <code>SCHED_FIFO</code> / <code>SCHED_RR</code> 实时策略（通常需要相应权限），体现了"通用分时 + 实时任务"并存的分类思想。</p>
<p>为兼顾前台交互与后台省电，Android 按进程重要性（前台、可见、服务、缓存等）赋予不同的 <code>oom_score_adj</code>，并通过 cgroup 的 cpuset 与 CPU 配额限制后台线程，使后台任务类似批处理般受限运行，而前台任务获得更充分的 CPU 时间。</p>
<div class="note">要点：这里的"批处理色彩"不是早期的磁带批处理，而是对后台任务施加资源上限，从而把有限的 CPU 时间优先让给交互式前台任务。</div>

<h3 class="sub">macOS · 分时与实时任务的混合调度</h3>
<p>macOS 的 XNU 把分时与实时需求统一在 Mach 调度框架中：普通进程按动态优先级分时运行，交互式任务因等待 I/O 而获得优先级提升；对时延敏感的音频、媒体线程可设置为实时策略，以固定高优先级抢占普通任务，内核同时对实时线程施加时间配额以防其独占 CPU。</p>
<p>系统还通过 GCD 的队列优先级（如高优先级、实用级、后台级）把不同类别的工作映射到相应优先级的线程，配合线程池实现"前台交互优先、后台批量任务限流"的分时效果；命令行下同样可用 <code>nice</code> / <code>renice</code> 调整进程优先级。</p>
</div>
"""

BODIES["ch1-3"] = r"""
<div class="panel">
<h2 class="sec">程序运行环境 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · 系统调用链路与 ELF 装入</h3>
<p>在 x86-64 Linux 上，一次 <code>write</code> 的完整链路是：glibc 封装函数 → 把调用号放入 <code>rax</code>、参数放入 <code>rdi / rsi / rdx / r10 / r8 / r9</code> → 执行 <code>syscall</code> 指令陷入内核 → <code>entry_SYSCALL_64</code> → <code>do_syscall_64()</code> → 查 <code>sys_call_table</code> → 调用 <code>sys_write</code> → 原路返回，结果放在 <code>rax</code>，负数表示 <code>-errno</code>。32 位兼容入口则是软件中断 <code>int 0x80</code>。</p>
<p>程序装入方面，链接器把目标文件拼成 ELF 可执行文件；运行时的动态链接由 <code>ld.so</code> 完成，映射各段的任务由内核的 <code>load_elf_binary()</code> 负责；进程的虚拟地址空间可用 <code>/proc/self/maps</code> 直接观察。</p>
<pre><code><span class="cm"># 跟踪一次 write 系统调用，观察用户态到内核态的陷入</span>
strace -e trace=write echo hello

<span class="cm"># 运行时动态链接：查看依赖的共享库</span>
ldd /bin/ls

<span class="cm"># ELF 程序头：观察代码段、数据段的装入位置</span>
readelf -l /bin/ls | head -n 24

<span class="cm"># 进程内存映像：代码段、堆、栈、共享库映射</span>
cat /proc/self/maps | head -n 12</code></pre>
<div class="note">要点：strace 正是借助系统调用跟踪机制观察上述链路；用户态只需按 ABI 准备好寄存器并执行陷入指令，具体服务例程由内核的系统调用表分发，返回值约定为负数表示错误。</div>

<h3 class="sub">Windows · Win32 API 到 ntdll 与系统调用</h3>
<p>Windows 分层清晰：应用程序调用 <strong>Win32 API</strong>（如 <code>WriteFile</code>，由 kernel32.dll 等提供），随后进入 <strong>ntdll.dll</strong> 中的 <code>Nt*</code> / <code>Zw*</code> 系统服务存根；在 x64 上存根执行 <code>syscall</code> 指令（x86 为 <code>sysenter</code>，更老的系统用 <code>int 0x2e</code>），由 <code>KiSystemCall64</code> 接管并经 SSDT（系统服务描述表）分发到对应的内核服务例程。用户代码运行在 ring 3，内核运行在 ring 0，不能跨层直接访问。</p>
<pre><code><span class="cm"># cmd：定位可执行文件、查看系统版本</span>
where notepad
ver

<span class="cm"># PowerShell：查看进程映像路径与命令行</span>
Get-CimInstance Win32_Process -Filter "Name='notepad.exe'" | Select-Object ProcessId, ExecutablePath, CommandLine

<span class="cm"># PowerShell：查看当前进程已加载的模块（DLL）</span>
Get-Process -Id $PID | Select-Object -ExpandProperty Modules | Select-Object -First 10 ModuleName</code></pre>
<div class="trap">易错点：<code>Nt*</code> / <code>Zw*</code> 是未正式文档化的内部存根，名称真实存在但不保证跨版本稳定；应使用 Win32 API。另外，<code>int 0x80</code> 是 32 位 Linux 的兼容入口，x86-64 Linux 与 x64 Windows 使用的是 <code>syscall</code> 指令，不要混用。</div>

<h3 class="sub">HarmonyOS · LiteOS 的向量中断与系统服务入口</h3>
<p>在带 MMU 的 OpenHarmony 标准系统上，用户态经 musl libc 发起系统调用陷入内核，地址空间由 MMU 隔离；在无 MMU 的 <strong>LiteOS-M</strong> 上，应用与内核常共享同一空间，系统服务以函数调用或软件中断（SVC）入口提供。硬件中断由向量中断控制器（如 Arm Cortex-M 的 NVIC）按中断向量分发，LiteOS 用 <code>LOS_HwiCreate</code> 注册处理函数、<code>LOS_HwiEnable</code> 使能中断，进入临界区时用 <code>LOS_IntLock</code> / <code>LOS_IntRestore</code> 保护现场。</p>
<div class="note">要点：外中断由外部设备异步触发，可在指令之间发生；异常由当前指令同步引起；系统调用由访管指令主动陷入。三者都会保存现场、切换到内核态，处理完成后恢复现场返回断点，这正是"中断处理流程"在真实系统里的统一落地。</div>

<h3 class="sub">Android · bionic 系统调用链与 ART 程序装入</h3>
<p>Android 本地层使用 <strong>bionic libc</strong>（而非 glibc）封装系统调用：调用经 bionic 存根准备参数后，由 <code>svc</code>（ARM64）或 <code>syscall</code>（x86-64）指令陷入 Linux 内核，再经内核的系统调用表分发到服务例程。为限制应用行为，Android 8 起通过 seccomp-bpf 过滤器限制第三方应用可使用的系统调用集合。</p>
<p>程序装入方面，安装时的 dex 字节码由 <code>dex2oat</code> 编译为 oat 文件（ELF 格式），运行时由 ART 的类加载器映射机器码并解释或执行；应用进程由 Zygote <code>fork()</code> 产生，本地动态库由 bionic 动态链接器 <code>linker64</code> 加载，各段映射同样遵循按需调页。</p>
<div class="note">要点：Android 的"陷入内核"最终仍走 Linux 的系统调用机制，只是 libc 换成了 bionic；ART 负责应用层的字节码到机器码转换与执行，不改变内核态与用户态的隔离边界。</div>

<h3 class="sub">macOS · libSystem 陷入与 dyld 装入 Mach-O</h3>
<p>macOS 应用通过 <strong>libSystem</strong>（其中 libsystem_kernel.dylib 提供 BSD/POSIX 封装）发起系统调用：封装函数准备好参数后，在 x86-64 上执行 <code>syscall</code> 指令陷入 XNU 内核，由分发例程转入 BSD 系统调用表或 Mach 陷阱处理；用户态与内核态相互隔离，参数需经内核校验后拷贝。</p>
<p>可执行文件格式是 <strong>Mach-O</strong>：内核装载器把 <code>__TEXT</code>、<code>__DATA</code> 等段映射到进程空间，随后 <code>dyld</code> 动态链接器加载并绑定所需的 dylib；系统库通常来自预链接的 dyld 共享缓存以加快启动，未引用的符号采用惰性绑定，第一次调用时才解析，与 Linux 下 ld.so 的按需装入思路一致。</p>
</div>
"""
