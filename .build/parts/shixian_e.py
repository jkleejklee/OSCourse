# -*- coding: utf-8 -*-
"""第五章实现页正文（HTML 片段）。对应 Linux / Windows / HarmonyOS / Android / macOS 真实机制。"""

BODIES = {}

BODIES["ch5-1"] = r"""
<div class="panel">
<h2 class="sec">I/O 基础与控制方式 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · 设备文件、中断上下半部与 DMA</h3>
<p>Linux 把设备抽象为 <code>/dev</code> 下的设备文件，用户用统一的 <code>open</code> / <code>read</code> / <code>write</code> / <code>ioctl</code> 系统调用访问。设备文件由<strong>主设备号</strong>（标识驱动）与<strong>次设备号</strong>（标识具体设备）区分；字符设备如 <code>/dev/tty</code>、<code>/dev/null</code>，块设备如 <code>/dev/sda</code>。字符驱动通过 <code>struct file_operations</code> 注册操作集，用 <code>alloc_chrdev_region</code> + <code>cdev_init</code> + <code>cdev_add</code> 完成注册。</p>
<pre><code><span class="cm"># 查看设备文件类型（c 字符设备 / b 块设备）与主、次设备号</span>
ls -l /dev/tty /dev/null /dev/sda
cat /proc/devices

<span class="cm"># 查看中断统计：各 CPU 收到的中断次数与中断控制器</span>
cat /proc/interrupts

<span class="cm"># 查看块设备目录与队列参数</span>
ls /sys/block/
cat /sys/block/sda/queue/hw_sector_size</code></pre>
<div class="note">
  <span class="label">顶半部与底半部</span><br>
  中断处理程序（顶半部）必须快速执行、不可睡眠；耗时工作推给底半部：<code>tasklet</code>（基于软中断，不可睡眠）或 <code>workqueue</code> 工作队列（<code>INIT_WORK</code> / <code>schedule_work</code>，运行在进程上下文、可睡眠）。也可用 <code>request_threaded_irq</code> 把处理放到内核线程。块设备真正的数据搬运由 DMA 完成：内核用 <code>dma_alloc_coherent</code> 分配一致性内存，用 <code>dma_map_single</code> / <code>dma_unmap_single</code> 建立与解除总线地址映射，分散缓冲用 <code>dma_map_sg</code>。
</div>

<h3 class="sub">Linux · 异步 I/O 的可观测入口</h3>
<p>新接口 <code>io_uring</code>（<code>io_uring_setup</code> / <code>io_uring_enter</code>，liburing 封装为 <code>io_uring_queue_init</code>、<code>io_uring_prep_read</code>、<code>io_uring_submit</code>）通过提交队列与完成队列两个环形缓冲区减少系统调用与拷贝，替代老的 <code>libaio</code>（<code>io_setup</code> / <code>io_submit</code> / <code>io_getevents</code>）。非阻塞打开使用 <code>O_NONBLOCK</code>，配合 <code>select</code> / <code>poll</code> / <code>epoll</code> 做就绪通知；<code>strace</code> 可以观察这些系统调用的实际发生。</p>
<pre><code><span class="cm"># 观察进程发起的 I/O 相关系统调用</span>
strace -e trace=read,write,io_uring_setup,io_uring_enter -p 1234

<span class="cm"># 查看当前进程打开的文件（含设备文件）</span>
ls -l /proc/self/fd

<span class="cm"># 查看页大小</span>
getconf PAGESIZE</code></pre>
<div class="trap">
  <span class="label">易错点</span><br>
  <code>dma_map_*</code> 之后、<code>dma_unmap_*</code> 之前 CPU 不应随意访问该缓冲；需要访问时要用 <code>dma_sync_single_for_cpu</code> / <code>dma_sync_single_for_device</code> 做缓存同步，否则可能读到陈旧数据。
</div>
</div>

<div class="panel">
<h2 class="sec">Windows、HarmonyOS、Android 与 macOS</h2>

<h3 class="sub">Windows · IRP、驱动栈与完成端口</h3>
<p>Windows 的 I/O 管理器把一次请求封装成 <strong>IRP</strong>（I/O Request Packet），沿设备栈逐层下发给驱动。WDM 驱动在 <code>DriverEntry</code> 中填写 <code>MajorFunction</code> 分发表，处理 <code>IRP_MJ_READ</code>、<code>IRP_MJ_WRITE</code>、<code>IRP_MJ_DEVICE_CONTROL</code>、<code>IRP_MJ_PNP</code> 等；处理完调用 <code>IoCompleteRequest</code> 向上返回，需要异步时用 <code>IoMarkIrpPending</code> 并返回 <code>STATUS_PENDING</code>。设备对象由 <code>IoCreateDevice</code> 创建，符号链接由 <code>IoCreateSymbolicLink</code> 暴露给 Win32。</p>
<p>用户态高并发异步 I/O 使用<strong>完成端口 IOCP</strong>：句柄以 <code>FILE_FLAG_OVERLAPPED</code> 打开后绑定到完成端口，<code>ReadFile</code> / <code>WriteFile</code> 传入 <code>OVERLAPPED</code> 立即返回，线程用 <code>GetQueuedCompletionStatus</code> 收割完成通知，避免为每个请求建线程。</p>
<pre><code><span class="cm">:: cmd：查看已加载的驱动程序</span>
driverquery /v /fo table

<span class="cm">:: cmd：查看系统驱动的名称与状态</span>
wmic sysdriver get Name,State,PathName

<span class="cm"># PowerShell：查看系统驱动与进程工作集</span>
Get-CimInstance Win32_SystemDriver | Select-Object Name,State,PathName
Get-Process -Name spoolsv | Format-List Name,Id,WorkingSet64</code></pre>
<div class="note"><span class="label">对照</span><br>Linux 的 <code>io_uring</code> 环形队列 ≈ Windows 的 IOCP 完成队列，都是"提交后立即返回 + 批量收割完成"；WDM 的 <code>MajorFunction</code> 分发表 ≈ Linux 的 <code>file_operations</code>。</div>

<h3 class="sub">HarmonyOS · HDF 驱动框架</h3>
<p>OpenHarmony 用 <strong>HDF</strong>（Hardware Driver Foundation）统一管理驱动：驱动以 <code>struct HdfDriverEntry</code> 描述，实现 <code>Bind</code>、<code>Init</code>、<code>Release</code> 三个回调并用 <code>HDF_INIT</code> 宏注册；框架通过 <code>HdfDeviceObject</code> 承载设备对象，驱动用 <code>HdfIoService</code> 向用户态发布服务，用户态按服务名绑定后由 <code>Dispatch</code> 回调统一收发请求，从而屏蔽总线与控制方式的差异。中断的顶半部/底半部、DMA 搬运等细节收敛在驱动内部，上层只看到统一的服务接口；轻量设备（LiteOS-M）侧更多使用 <code>LOS_*</code> 系列接口，面向的资源受限形态不同。</p>
<div class="trap"><span class="label">易错点</span><br>不要把手写的字符设备框架与 HDF 混淆：HDF 由框架负责设备节点创建与服务发布，驱动只需实现 <code>HdfDriverEntry</code> 的三个回调。</div>

<h3 class="sub">Android · Binder、Input 子系统与 WakeLock</h3>
<p>Android 基于 Linux 内核，但应用一般不直接打开设备节点：摄像头、音频、输入等能力由 <strong>Binder</strong> 暴露的 <code>CameraService</code>、<code>AudioFlinger</code>、<code>InputManagerService</code> 等系统服务代理，服务进程再访问 <code>/dev</code> 下的真实设备，既统一了接口也完成权限隔离。输入子系统中 <code>InputReader</code> 用 <code>epoll</code> 监听 <code>/dev/input/event*</code>，把原始事件交给 <code>InputDispatcher</code> 按窗口分发，对应"中断 → 缓冲队列 → 上层消费者"的通路。电源管理用 <strong>WakeLock</strong>：持有锁期间阻止系统休眠，处理完必须及时释放，否则会持续耗电。</p>

<h3 class="sub">macOS · IOKit、GCD 与 NVMe 驱动</h3>
<p>macOS/XNU 用 <strong>IOKit</strong> 描述设备与驱动：驱动按 <code>IOService</code> 类层次组织，依据"匹配（matching）"原则绑定硬件与服务；用户态通过 <code>IOKitLib</code> 找到服务，再用 <code>IOConnectCallStructMethod</code> 等方法发出请求，底层转成对设备的读写与控制。中断处理通常在驱动的工作循环（work loop）中配合 <code>IOInterruptEventSource</code> 把耗时部分延后。异步任务大量使用 <strong>Grand Central Dispatch</strong>：把工作以 block 投递到串行或并发队列，由系统线程池调度，避免为每个 I/O 建线程。NVMe SSD 由 <code>IONVMeFamily</code> 驱动管理多队列提交与完成。</p>
</div>
"""

BODIES["ch5-2"] = r"""
<div class="panel">
<h2 class="sec">设备独立软件 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · 缓冲、设备节点与预读</h3>
<p>Linux 块层以 <code>struct bio</code> 描述一次 I/O：<code>bio_alloc</code> 分配，设置 <code>bi_disk</code> 与 <code>bi_iter.bi_sector</code>，<code>bio_add_page</code> 挂上内存页，再 <code>submit_bio</code> 提交给请求队列。上层页缓存（page cache）把多次小写合并为较大块，起到的正是"缓冲、协调粒度"的作用；预读量可在 <code>/sys/block/&lt;dev&gt;/queue/read_ahead_kb</code> 调整。</p>
<pre><code><span class="cm"># 设备节点由 devtmpfs + udev 动态创建，主/次设备号可查</span>
ls -l /dev/ttyS0 /dev/sda1
udevadm info -q all -n /dev/sda1 | head -20

<span class="cm"># 查看页缓存相关内存统计与预读参数</span>
grep -E '^(Cached|Buffers|Dirty):' /proc/meminfo
cat /sys/block/sda/queue/read_ahead_kb</code></pre>
<div class="note">
  <span class="label">设备回收</span><br>
  设备关闭时驱动依次释放请求、注销 cdev（<code>cdev_del</code>）与设备号（<code>unregister_chrdev_region</code>），udev 根据 uevent 删除对应 <code>/dev</code> 节点。
</div>

<h3 class="sub">Linux · 统一驱动接口与假脱机打印</h3>
<p>设备独立层通过 <code>struct file_operations</code> 向上提供统一接口，驱动实现 <code>.open</code> / <code>.read</code> / <code>.write</code> / <code>.unlocked_ioctl</code> 等；用户缓冲与内核缓冲之间用 <code>copy_from_user</code> / <code>copy_to_user</code> 传递。SPOOLing 在 Linux 上体现为 CUPS 打印系统：作业先进入 <code>/var/spool/cups</code> 假脱机目录，由 <code>cupsd</code> 后台送到物理打印机，用户提交后无需等待真正打印完成。</p>
<pre><code><span class="cm"># CUPS / 传统打印工具：作业先入假脱机队列</span>
lpstat -p -d
lpr -P myprinter report.pdf
lpq -P myprinter
lprm -P myprinter

<span class="cm"># 观察统一接口上的系统调用</span>
strace -e trace=openat,read,write,ioctl -p 1234</code></pre>
<div class="trap"><span class="label">易错点</span><br>设备独立性来自"逻辑设备名 → 统一接口 → 具体驱动"的映射链；把物理设备名写死在应用里就失去了可移植性。缓冲池的具体实现可以不同，但向上提供的语义应保持一致。</div>
</div>

<div class="panel">
<h2 class="sec">Windows、HarmonyOS、Android 与 macOS</h2>

<h3 class="sub">Windows · I/O 管理器与打印后台处理程序</h3>
<p>Windows 的 I/O 管理器提供与设备无关的统一接口：Win32 的 <code>CreateFile</code> / <code>ReadFile</code> / <code>WriteFile</code> / <code>DeviceIoControl</code> 被包装为 IRP 下发，缓存管理器（Cache Manager）在内核中做数据缓存与延迟写，使应用面对的是一致的文件/设备视图。独占打印机的"假脱机"由 <strong>Print Spooler</strong>（<code>spoolsv.exe</code>）实现：应用调用 <code>OpenPrinter</code>、<code>WritePrinter</code> 把作业写入后台队列，spooler 再调度送到物理设备，<code>WritePrinter</code> 返回时打印往往还没真正完成。</p>
<pre><code><span class="cm">:: cmd：查询打印后台服务状态</span>
sc query Spooler

<span class="cm">:: cmd：查看打印机名称、驱动与端口</span>
wmic printer get Name,DriverName,PortName

<span class="cm"># PowerShell：查看后台服务与假脱机目录</span>
Get-Service -Name Spooler | Format-List Name,Status,StartType
Get-ChildItem C:\Windows\System32\spool\PRINTERS</code></pre>
<div class="note"><span class="label">对照</span><br>Windows 打印 spooler ≈ Linux CUPS：<code>WritePrinter</code> 与 <code>lpr</code> 都只是把数据交给后台队列，真正的设备输出是异步的，这正是"把独占设备改造成逻辑上可共享的虚拟设备"的落地。</div>

<h3 class="sub">HarmonyOS · HDF 统一服务接口与缓冲</h3>
<p>HDF 通过 <code>HdfIoService</code> 与 <code>Dispatch</code> 回调提供设备无关的访问入口：用户态按服务名绑定服务并发送请求，驱动实现 <code>Dispatch</code> 处理具体命令，框架负责请求封装与跨进程传递，应用因此不必关心设备挂在哪条总线上。内存受限设备上用 <code>LOS_MemAlloc</code> / <code>LOS_MemFree</code>（LiteOS-M）管理缓冲块，通过预分配缓冲池避免频繁分配造成碎片；缓冲池实现可以不同，但向上提供的读写语义保持一致。</p>

<h3 class="sub">Android · HAL 服务化与共享缓冲</h3>
<p>Android 的设备独立性体现为 Binder + HAL：硬件抽象层（HIDL/AIDL 接口）把 <code>/dev</code> 设备的差异隐藏在稳定接口之后，Framework 通过 Binder 调用 <code>CameraService</code>、<code>AudioFlinger</code> 等系统服务，再由服务访问具体设备节点。缓冲方面用 <code>BufferQueue</code> / <code>GraphicBuffer</code> 配合 <code>dma_buf</code> 在生产者与消费者之间共享，避免多次拷贝；打印则由系统打印服务把作业排入后台队列，应用提交后即可返回。</p>

<h3 class="sub">macOS · IOKit 统一接口与假脱机</h3>
<p>IOKit 提供设备无关的访问方式：驱动注册为 <code>IOService</code>，用户态通过 <code>IOServiceGetMatchingService</code> 匹配服务，再用 <code>IOConnectCallStructMethod</code> 发出请求，应用不依赖具体端口或寄存器。缓冲方面 XNU 的统一缓冲缓存（unified buffer cache）同时服务文件页与设备页，<code>IOSurface</code> 让图形缓冲在进程间共享。打印走 CUPS 假脱机：作业进入 <code>/var/spool/cups</code>，由 <code>cupsd</code> 后台调度到物理打印机。</p>
</div>
"""

BODIES["ch5-3"] = r"""
<div class="panel">
<h2 class="sec">外存管理与磁盘调度 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · I/O 调度器与可观测命令</h3>
<p>Linux 块层把调度器做成可替换模块，内核中由 <code>struct elevator_type</code>（传统电梯框架）和 blk-mq 的 <code>struct blk_mq_sched_ops</code> 描述。常见调度器有 <code>mq-deadline</code>（按截止时间与顺序排序，兼顾公平与延迟）、<code>bfq</code>（预算公平队列）、<code>kyber</code>（面向快速设备）以及 <code>none</code>（不做调度，适合 NVMe）。可通过 sysfs 在线查看和切换，这正是"SCAN / C-SCAN 等调度思想"在现代内核中的落地。</p>
<pre><code><span class="cm"># 查看/切换调度器（方括号内为当前值）</span>
cat /sys/block/sda/queue/scheduler
echo mq-deadline | sudo tee /sys/block/sda/queue/scheduler

<span class="cm"># 观察磁盘结构与调度器</span>
lsblk -o NAME,TYPE,SCHED,ROTA</code></pre>
<div class="note">
  <span class="label">电梯算法的演进</span><br>
  早期 <code>cfq</code> / <code>noop</code> 针对机械盘：CFQ 按进程做公平调度，noop 只做合并与 FIFO。NVMe 等快速设备随机访问代价很低，调度器设为 <code>none</code> 往往更合适——这正是"SSD 无需寻道优化"原理在系统中的体现。
</div>

<h3 class="sub">Linux · NVMe SSD、F2FS 与 TRIM</h3>
<p>NVMe SSD 表现为 <code>/dev/nvme0n1</code> 等设备，内核由 <code>nvme</code> 驱动管理多队列与提交/完成队列；<code>nvme-cli</code> 的 <code>nvme list</code>、<code>nvme smart-log</code> 可查看容量与磨损等健康信息。针对闪存特性设计的 <strong>F2FS</strong>（Flash-Friendly File System）以日志结构写、支持 TRIM 与垃圾回收；<code>fstrim</code> 把可回收块信息通知 SSD，配合 FTL 做磨损均衡。</p>
<pre><code><span class="cm"># NVMe 设备与健康信息</span>
nvme list
nvme smart-log /dev/nvme0

<span class="cm"># 建立并使用 F2FS，定期下发 TRIM</span>
sudo mkfs.f2fs -f /dev/nvme0n1p1
sudo mount -t f2fs /dev/nvme0n1p1 /mnt
sudo fstrim -v /mnt</code></pre>
<div class="trap"><span class="label">易错点</span><br>不要把 <code>fstrim</code> 与"立刻擦除"画等号：它只是把可回收的逻辑块地址告诉 SSD，实际擦除与磨损均衡仍由控制器 FTL 在后台决定。</div>
</div>

<div class="panel">
<h2 class="sec">Windows、HarmonyOS、Android 与 macOS</h2>

<h3 class="sub">Windows · 存储栈与 TRIM</h3>
<p>Windows 存储驱动栈由磁盘类驱动 <code>disk.sys</code>、分区管理 <code>partmgr.sys</code> 以及端口/微端口驱动 <code>storport.sys</code>、<code>stornvme.sys</code> 组成；请求在类驱动层进行排序与合并，再经端口驱动发给设备。PowerShell 的 <code>Get-PhysicalDisk</code> / <code>Get-Disk</code> 可查看物理盘及其介质类型，<code>Optimize-Volume -ReTrim</code> 与 <code>fsutil behavior set DisableDeleteNotify 0</code> 用于开启/执行 TRIM。</p>
<pre><code><span class="cm"># PowerShell：查看物理磁盘与介质类型</span>
Get-PhysicalDisk | Format-Table FriendlyName,MediaType,Size
Get-Disk | Format-Table Number,HealthStatus

<span class="cm">:: cmd：查询 TRIM 状态</span>
fsutil behavior query DisableDeleteNotify

<span class="cm"># PowerShell：对卷下发 TRIM</span>
Optimize-Volume -DriveLetter C -ReTrim -Verbose</code></pre>
<div class="note"><span class="label">对照</span><br>Windows 没有像 Linux <code>/sys/block/*/queue/scheduler</code> 那样向用户开放的可切换电梯调度器；排序策略由存储栈内部实现，这一点在考题中常与 Linux 混淆。</div>

<h3 class="sub">HarmonyOS · 块存储与文件系统</h3>
<p>OpenHarmony 标准系统基于 Linux 内核，eMMC / UFS / NVMe 由内核块设备层统一管理，文件系统常用 ext4、f2fs（轻量设备常用 LittleFS），可通过挂载与容量工具观察存储使用情况；HDF 则通过统一的设备服务把块设备能力提供给上层，屏蔽具体介质差异。闪存有"先擦后写"与写放大问题，TRIM 只是把可回收块通知控制器，实际擦除与磨损均衡由 FTL 决定。</p>
<div class="trap"><span class="label">易错点</span><br>在 SSD / UFS 上评估性能时，<strong>顺序</strong>吞吐不能代表随机读写能力；闪存随机写受"先擦后写"与写放大影响，这与机械盘的"寻道 + 旋转延迟"是完全不同的瓶颈来源。</div>

<h3 class="sub">Android · 块设备、vold 与闪存适配</h3>
<p>Android 沿用 Linux 块层：eMMC / UFS 设备表现为 <code>/dev/block/</code> 下的节点，<code>vold</code>（Volume Daemon）负责分区挂载与热插拔，<code>/data</code> 分区常用 ext4 或 f2fs，系统分区以只读的 dm-verity 做完整性校验，对外存储通过 FUSE 呈现统一视图。针对闪存，系统支持下发 TRIM 通知控制器回收无效块；由于随机写受写放大影响，评估存储性能不能只看顺序吞吐。</p>

<h3 class="sub">macOS · IOKit 存储驱动与 APFS</h3>
<p>XNU 的存储栈由 IOKit 块设备驱动（NVMe 用 <code>IONVMeFamily</code>，SATA 用 <code>IOAHCIBlockStorage</code>）与文件系统层组成，请求经 <code>IOBlockStorageDriver</code> 统计与排队。默认文件系统 APFS 支持快照、克隆与空间共享，并对 SSD 下发 TRIM；XNU 用统一缓冲缓存减少复制。macOS 不向用户开放类似 Linux <code>/sys/block/*/queue/scheduler</code> 的可切换电梯调度器，排序策略由驱动和内核内部实现。</p>
</div>
"""
