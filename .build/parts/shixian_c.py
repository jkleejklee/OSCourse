# -*- coding: utf-8 -*-
"""实现页正文数据：ch2-4 死锁、ch3-1 内存管理基础、ch3-2 虚拟内存管理。对应 Linux / Windows / HarmonyOS / Android / macOS 真实机制。"""

BODIES = {}

BODIES["ch2-4"] = r"""
<div class="panel">
<h2 class="sec">死锁 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · lockdep 锁依赖验证器</h3>
<p>Linux 内核用 <strong>lockdep</strong>（lock validator，编译开关 <code>CONFIG_LOCKDEP</code>）在运行时验证锁的获取顺序。它把每次加锁建模成"锁类"之间的依赖边，一旦发现闭环就报告"possible circular locking dependency detected"，从而在死锁真正发生前暴露 AB-BA 锁顺序反转、重复加锁、加锁不平衡等问题。检测信息可通过 <code>/proc/lockdep</code>、<code>/proc/lockdep_stats</code> 查看。</p>
<pre><code><span class="cm"># 确认内核启用了 lockdep，并查看锁依赖统计</span>
grep CONFIG_LOCKDEP /boot/config-$(uname -r)
cat /proc/lockdep_stats
cat /proc/lockdep

<span class="cm"># 锁顺序告警会打印到内核日志</span>
dmesg | grep -i "circular locking"
dmesg | grep -i "lockdep"</code></pre>
<div class="grid">
  <div class="card"><h5>检测手段 <span class="tag">运行期</span></h5><p>每次加锁时检查是否形成锁依赖环，命中则把警告写入内核日志，可用 <code>dmesg</code> 查看。</p></div>
  <div class="card"><h5>断言辅助 <span class="tag g">调试</span></h5><p><code>lockdep_assert_held()</code> 可断言调用路径已持有指定锁，帮助维护内核锁定规则。</p></div>
</div>

<h3 class="sub">Linux · OOM killer 与资源耗尽</h3>
<p>当系统内存耗尽、无法为进程分配页框时，内核走 <strong>OOM</strong>（Out Of Memory）路径：<code>out_of_memory()</code> 调用 <code>select_bad_process()</code> 与 <code>oom_badness()</code> 为每个进程打分，选出"最不值得保留"的进程发送 <code>SIGKILL</code> 回收其内存。这是内存资源枯竭时的最后手段。</p>
<pre><code><span class="cm"># 调低自身被 OOM killer 选中的概率（-1000 表示永不选中）</span>
echo -1000 &gt; /proc/self/oom_score_adj
cat /proc/self/oom_score_adj

<span class="cm"># 查看 OOM 记录与当前打分</span>
dmesg | grep -i "out of memory"
cat /proc/self/oom_score

<span class="cm"># 内存耗尽时直接杀掉触发分配的进程</span>
sysctl vm.oom_kill_allocating_task=1</code></pre>
<div class="note"><span class="label">定位区分</span><br><code>lockdep</code> 针对的是<strong>锁顺序死锁</strong>（互斥与循环等待），OOM killer 针对的是<strong>内存耗尽</strong>。二者都不使用银行家算法：通用操作系统不做"预知最大需求"的死锁避免，而是靠锁顺序约定、运行期检测与回收机制应对。</div>

<h3 class="sub">Windows · 等待链遍历与卡死诊断</h3>
<p>Windows 提供 <strong>WCT</strong>（Wait Chain Traversal，等待链遍历）API，从线程出发遍历它等待的同步对象（关键段、互斥体、事件、线程/进程句柄等），构造等待图并识别环路，从而定位死锁。任务管理器与资源监视器中的"分析等待链"正是基于该机制。它与 lockdep 互为补充：一个在加锁时预防式检测，一个在卡住后诊断式分析。</p>
<pre><code><span class="cm">:: 查看进程与线程，先定位无响应的目标进程</span>
tasklist
tasklist /v

<span class="cm">:: PowerShell：按工作集排序观察内存占用</span>
Get-Process | Sort-Object WS -Descending | Select-Object -First 10 Id, ProcessName, WS

<span class="cm">:: 打开资源监视器，用"分析等待链"查看阻塞关系</span>
resmon

<span class="cm">:: 必要时强制结束卡死进程以打破等待环</span>
taskkill /PID 1234 /F</code></pre>
<div class="trap"><span class="label">易错点</span><br>死锁检测与解除是两回事：lockdep、WCT 只负责"发现"，真正的"解除"仍需外部干预（如终止线程、重启服务）。教科书中的银行家算法属于<strong>避免</strong>策略，在主流通用内核中并未作为死锁处理机制落地。</div>

<h3 class="sub">HarmonyOS · 轻量内核的同步与防阻塞设计</h3>
<p>HarmonyOS 的轻量内核 <strong>LiteOS</strong> 以实时性为目标，互斥锁 <code>LOS_MuxPend</code> / <code>LOS_MuxPost</code> 支持传入超时时间，使任务不会无限期阻塞在锁上；创建互斥锁时可启用 <code>LOS_MUX_PRIO_INHERIT</code> 优先级继承，抑制因高优先级任务等待低优先级任务持锁而产生的优先级反转。</p>
<p>对于 AB-BA 这类循环等待，轻量内核一般不内置类似 Linux lockdep 的通用运行期锁依赖环检测，而是依靠统一的加锁顺序约定、避免跨层嵌套持锁，以及"临界区内不调用可能阻塞的接口"等编码纪律来预防；发生卡死时主要靠看门狗与超时恢复机制兜底。</p>

<h3 class="sub">Android · Java 层与 Native 层的死锁治理</h3>
<p>Android 在 Native 层沿用 Linux 的 <code>pthread_mutex</code> 与 futex；Java/Kotlin 层的 <code>synchronized</code> 由 ART 虚拟机的 Monitor（互斥量加条件变量）实现，<code>ReentrantLock</code> 等基于 AQS 的锁最终也落到 futex 等待。Binder 调用中若服务端持锁回调客户端，容易与客户端的锁顺序形成环路，因此 Binder 与系统服务强调固定的锁层级，并避免在持锁时跨进程回调。</p>
<p>system_server 内置 <strong>Watchdog</strong>：它周期性检查关键锁是否被长时间持有，一旦判定死锁就主动结束 system_server，由 init 重启以恢复系统；应用主线程阻塞过久则触发 ANR，属于用户体验层面的卡死检测而非真正的死锁解除。</p>

<h3 class="sub">macOS · XNU 的锁与优先级反转抑制</h3>
<p>macOS 的 XNU 内核提供 <code>os_unfair_lock</code>、<code>pthread_mutex</code> 等同步原语。早期的 <code>OSSpinLock</code> 因在优先级反转场景下会浪费大量 CPU 而被废弃，取而代之的 <code>os_unfair_lock</code> 在等待时进入内核阻塞，不再空转。</p>
<p>XNU 用 <strong>turnstile</strong>（旋转门）机制在持有锁的任务之间传递优先级：当高优先级线程等待低优先级线程持有的锁时，后者临时继承高优先级，尽快释放锁，从而降低优先级反转与由此引发的间接阻塞。对卡死线程，可用 <code>sample</code>、<code>spindump</code> 采样调用栈，观察哪些线程停在锁等待上。</p>
<div class="note"><span class="label">横向对照</span><br>四条路线各有侧重：Linux lockdep 在加锁时预防式发现环路，Windows WCT 在卡住后诊断等待链，Android 用 Watchdog 超时重启兜底，macOS 用 turnstile 抑制优先级反转。它们都不采用银行家算法式的死锁避免。</div>
</div>
"""


BODIES["ch3-1"] = r"""
<div class="panel">
<h2 class="sec">内存管理基础 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · 伙伴系统与 slab 分配器</h3>
<p>Linux 的物理内存分配以<strong>伙伴系统</strong>（buddy allocator）为核心：把空闲页框按 2 的幂（order = 0…10，每块含 1、2、4…1024 页）链入 <code>free_area</code> 数组；分配时从合适链表取块，不足则把大块对半拆分，释放时与"伙伴"合并，从而减少外部碎片。上层再叠加 <strong>slab 分配器</strong>，把整页切成同尺寸小对象缓存，服务 <code>kmalloc</code> 这类小块频繁申请，减少内部碎片与初始化开销。</p>
<pre><code><span class="cm"># 查看伙伴系统各 order 的空闲块数</span>
cat /proc/buddyinfo

<span class="cm"># 查看 slab 缓存（slabtop 为交互式实时视图）</span>
cat /proc/slabinfo
slabtop -o

<span class="cm"># 页大小与按页统计的内存信息</span>
getconf PAGESIZE
cat /proc/self/statm</code></pre>

<h3 class="sub">Linux · fork 写时复制与多级页表</h3>
<p><code>fork()</code> 经 <code>copy_process()</code> 创建子进程，<code>dup_mmap()</code> 复制父进程的页表项，但把父子页表项都标记为<strong>只读</strong>，并让它们指向同一批物理页——这就是<strong>写时复制</strong>（COW）。任一方真正写入时触发写保护缺页异常，由 <code>handle_mm_fault()</code> → <code>wp_page_copy()</code> 为写入方复制出独立页框，避免 fork 时的大规模数据拷贝。</p>
<p>地址转换采用多级页表：x86-64 常见四级 <code>PGD → PUD → PMD → PTE</code>（五级增加 <code>P4D</code>），<code>CR3</code> 寄存器指向顶级页表基址。多级结构只为实际使用的虚拟区间建立下级页表，节省内存；<strong>TLB</strong> 缓存近期页表项，并用 PCID/ASID 标记地址空间，减少进程切换时的 TLB 冲刷。</p>
<pre><code><span class="cm"># 查看进程的虚拟/常驻内存与页错误统计</span>
cat /proc/self/status
cat /proc/self/statm
ps -o pid,minflt,majflt,rss,comm -p $$

<span class="cm"># 查看进程映射及每段的常驻页（pmap 来自 procps）</span>
pmap -x $$</code></pre>
<div class="note"><span class="label">分段在哪里</span><br>x86-64 弱化了分段，把段基址大多置 0，实际靠分页做地址转换；但保留 <code>fs</code>/<code>gs</code> 段用于线程本地存储（TLS），这体现了分段"便于按逻辑用途组织地址空间"的思想。</div>

<h3 class="sub">Windows · 工作集与按需提交</h3>
<p>Windows 的<strong>工作集</strong>（Working Set）是进程当前驻留物理内存的页面集合。工作集管理器在内存紧张时修剪工作集，把页面移到备用/修改链表。应用可通过 <code>GetProcessWorkingSetSizeEx</code>、<code>SetProcessWorkingSetSizeEx</code> 查询或设定工作集上下限，<code>EmptyWorkingSet</code> 主动清空工作集。虚拟地址则通过 <code>VirtualAlloc</code>（保留 <code>MEM_RESERVE</code> / 提交 <code>MEM_COMMIT</code>）与 <code>VirtualFree</code> 管理，体现"先保留地址、用到时才分配物理页"。</p>
<pre><code><span class="cm">:: 查看系统内存概况（含页面文件信息）</span>
systeminfo

<span class="cm">:: 查看进程列表及其内存占用</span>
tasklist

<span class="cm">:: PowerShell：按工作集和提交内存排序</span>
Get-Process | Sort-Object WS -Descending | Select-Object -First 10 Id, ProcessName, WS, PM, VM

<span class="cm">:: 关注提交字节与可用内存计数器</span>
Get-Counter '\Memory\Committed Bytes','\Memory\Available MBytes'</code></pre>

<h3 class="sub">HarmonyOS · LiteOS 动态内存管理</h3>
<p>面向无 MMU 的单片机场景，<strong>LiteOS-M</strong> 用 <code>LOS_MemInit</code> 在一段内存上初始化动态内存池，再由 <code>LOS_MemAlloc</code> / <code>LOS_MemFree</code> / <code>LOS_MemRealloc</code> 按首次适应等策略从空闲链表切分与回收；固定小块可用 <code>LOS_MemboxAlloc</code> 避免碎片。带 MMU 的 <strong>LiteOS-A</strong> 则引入虚拟内存，物理页框采用伙伴算法按 2 的幂管理，支撑更完整的进程隔离。</p>

<h3 class="sub">Android · ashmem、ART 分配器与低内存回收</h3>
<p>Android 的 Native 层沿用 Linux 伙伴系统与 slab；进程间共享大块内存（如图形缓冲）使用 <strong>ashmem</strong>（匿名共享内存，设备节点 <code>/dev/ashmem</code>），它支持 pin/unpin 语义，未 pin 的页在内存紧张时可由内核直接回收，配合 Binder 传递文件描述符实现零拷贝共享。</p>
<p>ART 虚拟机管理 Java 堆对象，小对象按 size class 由 <strong>rosalloc</strong>（runs-of-slots 分配器）分槽分配，减少碎片并支持并发回收。内存不足时由 <strong>lmkd</strong> 守护进程依据进程优先级（<code>oom_score_adj</code>）与内存压力杀掉低优先级进程，这是 Linux OOM killer 的 Android 化增强。</p>

<h3 class="sub">macOS · XNU 的 zone 分配与压缩内存</h3>
<p>XNU 内核用 <strong>zone</strong> 机制按对象类型缓存固定大小的内核对象，作用类似 slab；物理页由 <code>vm_page</code> 结构描述，空闲页按链表维护。Apple Silicon 的统一内存架构让 CPU 与 GPU 共享同一物理内存，减少了拷贝。</p>
<p>自 OS X Mavericks 起引入的 <strong>VM 压缩</strong>（Compressor）在换出到磁盘之前，先把不活跃页压缩后留在内存的压缩存储区，避免抖动式磁盘 I/O；Activity Monitor 的 <strong>Memory Pressure</strong> 图反映系统内存压力，压力升高时系统会依次触发压缩、缓存回收与换出。</p>
<div class="trap"><span class="label">易错点</span><br>伙伴系统主要减少<strong>外部碎片</strong>，内部碎片仍存在（分配 2 的幂可能大于实际需要）；slab/zone 针对小对象缓存减少内部碎片与构造开销。LiteOS-M 无 MMU，没有虚拟地址到物理地址的转换，这与 Linux/Windows 的分页机制有本质区别。</div>
</div>
"""


BODIES["ch3-2"] = r"""
<div class="panel">
<h2 class="sec">虚拟内存管理 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · 缺页异常、kswapd 与交换</h3>
<p>访问不在内存的页时，CPU 触发缺页异常，x86 入口 <code>do_page_fault()</code> 转入 <code>handle_mm_fault()</code>，再按页表项情形分派：匿名页首次访问走 <code>do_anonymous_page()</code>，文件映射页走 <code>do_fault()</code>，从交换区换入走 <code>do_swap_page()</code>，写保护触发 COW 走 <code>wp_page_copy()</code>。当内存不足时，后台内核线程 <code>kswapd</code> 依据 active/inactive LRU 链表挑选冷页换出；<code>/proc/sys/vm/swappiness</code> 调节换出匿名页的倾向。交换区由 <code>mkswap</code> 创建、<code>swapon</code> 启用。</p>
<pre><code><span class="cm"># 查看交换区与换出倾向，启停交换</span>
cat /proc/swaps
sysctl vm.swappiness
swapon /dev/sda2
swapoff -a

<span class="cm"># 观察换入换出（si/so）与缺页相关的系统活动</span>
vmstat 1 5
grep -E "pgfault|pgmajfault|pgpgin|pgpgout" /proc/vmstat</code></pre>

<h3 class="sub">Linux · mmap、VMA 与页表观测</h3>
<p><code>mmap(2)</code> 把文件或匿名区域映射进进程地址空间，内核为其建立 <code>vm_area_struct</code>（VMA）并在首次访问时才分配物理页。通过 <code>/proc/self/maps</code> 可查看进程的虚拟映射，<code>/proc/self/pagemap</code> 可查询虚拟页号到物理页框号的映射，<code>mincore()</code> 可判断某段页是否已驻留内存。</p>
<pre><code><span class="cm"># 查看进程的虚拟映射区间</span>
cat /proc/self/maps

<span class="cm"># 查看虚拟页到物理页框的映射（需相应权限）</span>
cat /proc/self/pagemap

<span class="cm"># 观察进程自身的缺页次数与常驻集</span>
ps -o pid,minflt,majflt,rss,comm -p $$
pmap -x $$</code></pre>
<div class="note"><span class="label">置换算法落地</span><br>内核并非实现教科书式的纯 LRU，而是用 LRU 链表的近似（双链表 + 访问位）配合二次机会思想，兼顾效果与开销——这正是 CLOCK 一类的工程折中。</div>

<h3 class="sub">Windows · 工作集修剪与内存映射文件</h3>
<p>Windows 的需求分页由内存管理器统一负责：进程有效页面集合即工作集，页面被访问时置位，工作集管理器定期修剪并将页面写入备用链表或磁盘。应用通过 <code>VirtualAlloc</code> 的 <code>MEM_RESERVE</code> / <code>MEM_COMMIT</code> 体现"先保留地址、用到时才提交物理页"的按需分配思想。内存映射文件用 <code>CreateFileMapping</code> 建立映射对象，<code>MapViewOfFile</code> 得到视图指针，<code>FlushViewOfFile</code> 将修改写回磁盘。</p>
<pre><code><span class="cm">:: 观察需求分页：页面读入速率与可用内存</span>
typeperf "\Memory\Page Reads/sec" "\Memory\Pages Input/sec" -sc 5

<span class="cm">:: PowerShell：查看进程工作集与提交内存</span>
Get-Process | Sort-Object WS -Descending | Select-Object -First 10 Id, ProcessName, WS, PM

<span class="cm">:: 查看虚拟内存（页面文件）配置</span>
systeminfo | findstr /C:"Virtual Memory"</code></pre>

<h3 class="sub">HarmonyOS · 轻量系统的按需调页取舍</h3>
<p>面向资源受限与实时场景，<strong>LiteOS-M</strong> 没有 MMU，地址即物理地址，因此不提供虚拟内存与请求分页，全书中的"按需调页、页面置换"在此层并不存在，内存靠分区池管理以保证延迟可预测。<strong>LiteOS-A</strong> 面向应用处理器，带 MMU 并实现虚拟地址到物理地址的页表映射与按需调页，支撑进程隔离；但实时子系统通常仍限制或禁用交换，因为换页带来的延迟抖动会破坏实时性。</p>
<div class="trap"><span class="label">对照小结</span><br>Linux 的 <code>kswapd</code> + LRU 近似、Windows 的工作集修剪，本质都是"按需调页 + 页面置换"的落地；而嵌入式 LiteOS-M 舍弃虚拟内存换取确定性。这种差异源于实时性与内存容量取舍，并非原理冲突。</div>

<h3 class="sub">Android · Zygote 共享与 lmkd 回收</h3>
<p>Android 应用进程由 <strong>Zygote</strong> fork 而来，通过写时复制共享已预加载的 framework 代码、资源与 ART 映射页，只有真正写入时才复制，显著降低多进程的内存开销与启动时间。应用地址空间的按需调页、文件映射与页缓存沿用 Linux 机制。</p>
<p>内存紧张时，<strong>lmkd</strong> 守护进程依据内存水位或 PSI（Pressure Stall Information）压力信号，按优先级挑选缓存进程杀掉以回收页面；较新的系统把压力判断从固定水位逐步转向 PSI，能更细腻地反映"缺页导致的停顿"。</p>

<h3 class="sub">macOS · Mach VM 抽象与换页策略</h3>
<p>XNU 的虚拟内存源自 Mach：地址空间由 <code>vm_map</code> 管理，其中每段区域用 <code>vm_map_entry</code> 描述，背后由 <code>vm_object</code> 加 pager（如 vnode pager、swap pager）提供数据来源。<code>fork</code> 与 <code>posix_spawn</code> 通过写时复制共享页，只有写入才为子进程生成私有副本。</p>
<p>XNU 维护 active、inactive、free 等页面链表，由 <code>pageout</code> 守护线程在系统内存紧张时扫描并换出冷页，采用类似二次机会的策略避免把刚用过的页换走。换出前先经过 VM 压缩器压缩不活跃页，压缩存储仍驻留内存，可显著减少磁盘换页；内存压力由系统统一的压力模型驱动压缩、清理与换出。</p>
<div class="note"><span class="label">横向对照</span><br>Linux 以 LRU 近似 + kswapd 落地页面置换，Windows 以工作集修剪落地，macOS 以 active/inactive 链表加压缩内存落地；Android 借 Zygote 的 COW 减少重复页，并用 lmkd 做进程级回收。它们都体现"按需调页 + 置换/回收"的思想。</div>
</div>
"""
