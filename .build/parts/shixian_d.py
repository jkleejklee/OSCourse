# -*- coding: utf-8 -*-
"""第四章 文件系统：ch4-1 / ch4-2 / ch4-3 实现页正文（HTML 片段）。对应 Linux / Windows / HarmonyOS / Android / macOS 真实机制。"""

BODIES = {}

BODIES["ch4-1"] = r"""
<div class="panel">
<h2 class="sec">文件系统基础 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · ext4 的 inode 与混合索引</h3>
<p>Linux 用 VFS 抽象文件，具体落到 ext4 时：每个文件（目录也是文件）都有一个内存 <code>struct inode</code>，对应磁盘上的 <code>struct ext4_inode</code>；目录内容由若干 <code>struct ext4_dir_entry_2</code> 组成，每项只存文件名、inode 号与记录长度。经典地址方案把 inode 中的 <code>i_block[15]</code> 用作<strong>混合索引</strong>：前 12 项直接指向数据块，第 13 项为一级间接、第 14 项为二级间接、第 15 项为三级间接。现代 ext4 默认改用 <strong>extent（区段）</strong>树来映射连续块，减少大文件的索引开销。磁盘被划分为多个<strong>块组</strong>，每组自带块位图、inode 位图与 inode 表。</p>
<pre><code><span class="cm"># 名字、inode 号与链接数</span>
ls -li file                           <span class="cm"># 第一列 inode 号，第二列硬链接数</span>
stat file                             <span class="cm"># 元数据：Inode、Links、Size、Blocks、时间</span>
stat -c '%i %h %s %n' file            <span class="cm"># 只取 inode 号 / 链接数 / 字节数 / 文件名</span>
<span class="cm"># 空间占用与 extent 映射</span>
df -h /                               <span class="cm"># 各文件系统总容量 / 已用 / 空闲</span>
du -sh dir                            <span class="cm"># 目录实际占用的磁盘空间</span>
filefrag -v file                      <span class="cm"># 查看 extent：逻辑块到物理块的映射</span>
sudo debugfs -R 'stat &lt;251&gt;' /dev/sda1  <span class="cm"># 直接读磁盘上的 inode 251</span></code></pre>
<div class="note"><span class="label">对照考点</span><br><code>ls -li</code> 的第二列就是 inode 中的 <code>i_links_count</code>；<code>stat</code> 输出的 <code>Links</code> 与之相同。两者都体现了"文件名与元数据分离、多个名字可指向同一 inode"。</div>

<h3 class="sub">Windows · NTFS 的主文件表 MFT</h3>
<p>NTFS 不做"目录项 + inode"的显式拆分，而是用 <strong>MFT（Master File Table，主文件表）</strong>统一管理：每个文件与目录都占一条约 1 KB 的<strong>文件记录</strong>，记录号相当于 inode 号。文件的属性（<code>$STANDARD_INFORMATION</code>、<code>$FILE_NAME</code>、<code>$DATA</code> 等）以"属性"形式存放：小文件的 <code>$DATA</code> 可直接<strong>常驻</strong>在 MFT 记录内，大文件则以非常驻属性指向外部簇。目录本身也是文件，用 <code>$INDEX_ROOT</code> / <code>$INDEX_ALLOCATION</code> 组成的 B+ 树索引组织目录项，加快按名查找。</p>
<pre><code><span class="cm">:: CMD：NTFS 链接与卷信息</span>
mklink /H hard.c target.c      <span class="cm"># 硬链接：多个名字指向同一 MFT 记录</span>
mklink soft.c target.c         <span class="cm"># 符号链接：文件内容为目标路径</span>
fsutil hardlink list target.c  <span class="cm"># 列出指向该文件记录的所有名字</span>
fsutil fsinfo ntfsinfo C:      <span class="cm"># 查看 MFT 区、每簇扇区数等卷参数</span>
dir /AL                        <span class="cm"># 列出带重解析点（符号链接）的项</span>
<span class="cm">:: PowerShell：查看链接属性</span>
Get-Item target.c | Select-Object FullName,Length,LinkType,Target</code></pre>
<div class="trap"><span class="label">易错点</span><br>NTFS 的硬链接仍然只能在同一卷内创建；<code>mklink /H</code> 产生的是同一文件记录的多个名字，而 <code>mklink soft.c target.c</code> 生成的是独立文件记录，删除 target 后符号链接失效。</div>

<h3 class="sub">HarmonyOS · HDF 与 FAT/exFAT 上的文件抽象</h3>
<p>OpenHarmony <strong>标准系统</strong>基于 Linux 内核，VFS、<code>inode</code> 与 <code>open</code>/<code>close</code>/<code>read</code>/<code>write</code> 语义与 Linux 一致，可使用 ext4、f2fs 等文件系统；存储设备由 <strong>HDF（Hardware Driver Foundation，硬件驱动框架）</strong>统一抽象，块设备驱动经 HDF 对接上层文件系统，屏蔽不同控制器的差异。<strong>轻量系统</strong>（LiteOS-M 类）面向资源受限设备，常用 FAT 文件系统（FatFs），其目录项与 FAT 表共同完成"名字 → 起始簇号"的定位：目录项记录文件名、属性、起始簇号与大小，FAT 表用显式链接串起后续簇。</p>
<div class="note"><span class="label">小结</span><br>同一个"文件名 → 元数据 → 数据块"模型，Linux 落在 inode + ext4，Windows 落在 MFT 文件记录 + NTFS，鸿蒙轻量设备落在 FAT 目录项 + FAT 表；名称不同，考纲原理相通。</div>

<h3 class="sub">Android · ext4/f2fs 与 FUSE 模拟外置存储</h3>
<p>Android 跑在 Linux 内核之上，<code>/system</code>、<code>/vendor</code>、<code>/data</code> 等分区通常使用 ext4 或 f2fs（较新设备多为 f2fs），因此"inode + extent + 位图"这套底层机制在 Android 上并未改变。每个应用安装时被分配独立的 Linux UID，其私有目录靠 UID 与 SELinux 隔离，本质仍是"文件名 → inode → 数据块"的映射。用户可见的外置存储并非直接暴露底层 FAT 卡：Android 11 起用 <strong>FUSE</strong> 守护进程（sdcardd）取代旧的 <strong>sdcardfs</strong>，在内核 FUSE 文件系统之上把内部存储模拟成统一的 <code>/sdcard</code> 视图，同时完成 UID/GID 与权限映射，并按应用身份过滤可见目录。敏感数据采用 <strong>FBE（File-Based Encryption，文件级加密）</strong>：每个文件或目录使用独立密钥，设备加密（DE）区开机后即可访问，凭据加密（CE）区需用户解锁后才可用，既支持"直接启动"，又实现按文件粒度的保护。</p>

<h3 class="sub">macOS · HFS+ 目录 B 树与 APFS 克隆</h3>
<p>macOS 的 XNU 内核通过 VFS 统一文件视图，现代系统默认使用 <strong>APFS（Apple File System）</strong>，老版本使用 <strong>HFS+</strong>。HFS+ 用 catalog B 树保存"文件名/目录 → 文件 ID"的映射，文件 ID 的角色类似 inode；分配文件（allocation file）则用位图标记空闲块。APFS 改为 64 位 inode 号、写时复制元数据与<strong>克隆文件</strong>：复制文件先只增加引用，只有某一方修改时才写入新块。APFS 的容器把多个卷放进同一空间池，各卷共享空闲空间，每个卷仍维护自己的元数据树。macOS 对硬链接与符号链接的支持与 Unix 一致，但不允许普通用户为目录建硬链接：在 HFS+ 时代，Time Machine 由系统自己用目录硬链接实现备份；在 APFS 上则改用只读<strong>快照（snapshot）</strong>，避免用户自建目录硬链接带来的环问题。</p>
</div>
"""

BODIES["ch4-2"] = r"""
<div class="panel">
<h2 class="sec">目录 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · dentry 缓存与目录系统调用</h3>
<p>Linux 把目录当作内容为"文件名 → inode 号"的特殊文件。VFS 用 <code>struct dentry</code> 在内存中缓存目录项与名字解析结果（dcache），加快路径查找：解析 <code>/home/stu/a.c</code> 时逐级查找 dentry，找不到才调用具体文件系统的 <code>lookup</code> 从磁盘读目录项；ext4 还为大目录建立 htree 索引加速按名查找。用户通过 <code>open</code>、<code>mkdir</code>、<code>rmdir</code>、<code>getdents64</code>、<code>rename</code>、<code>chdir</code> 等系统调用操作目录；C 库的 <code>opendir</code>/<code>readdir</code> 是对 <code>getdents64</code> 的封装。</p>
<pre><code><span class="cm"># 观察目录项与链接</span>
ls -li                 <span class="cm"># 列出每个名字的 inode 号与链接数</span>
ln a.c b.c             <span class="cm"># 硬链接：同一 inode，多个目录项</span>
ln -s /path/a.c s.c    <span class="cm"># 软链接：目录项内容是路径</span>
readlink -f s.c        <span class="cm"># 解析软链接指向的最终路径</span>
namei -l /home/stu/a.c <span class="cm"># 逐级显示路径解析过程</span>
tree /home             <span class="cm"># 以树形显示目录层次</span></code></pre>
<div class="note"><span class="label">要点</span><br>目录中的 <code>.</code> 与 <code>..</code> 是特殊目录项，分别指向本目录与父目录 inode；它们由文件系统在创建目录时自动填入，使相对路径解析成为可能。</div>

<h3 class="sub">Windows · NTFS 目录索引与 junction / 符号链接</h3>
<p>NTFS 的目录以 B+ 树索引组织（<code>$INDEX_ROOT</code> 为根、超出后转为 <code>$INDEX_ALLOCATION</code>），并同时保留 8.3 短名与长文件名，按名查找效率高于线性扫描目录。Win32 提供 <code>CreateDirectory</code>、<code>RemoveDirectory</code>、<code>FindFirstFile</code>/<code>FindNextFile</code> 进行目录创建与遍历；链接方面既支持硬链接，也支持两类"重解析点"：<strong>目录联结 junction</strong>（<code>mklink /J</code>，仅用于目录，目标须为本地卷上的绝对路径）与<strong>符号链接</strong>（<code>mklink /D</code> 指向目录、不带 <code>/D</code> 指向文件，可指向网络路径）。</p>
<pre><code><span class="cm">:: CMD：目录与链接</span>
mkdir newdir
mklink /J junc C:\Data\Target   <span class="cm"># 目录联结（junction），仅目录</span>
mklink /D link C:\Data\Target   <span class="cm"># 目录符号链接</span>
dir /AL                         <span class="cm"># 列出带重解析点的链接项</span>
fsutil reparsepoint query link  <span class="cm"># 查看重解析点数据（保存的目标路径）</span>
<span class="cm">:: PowerShell：查看链接类型与目标</span>
Get-ChildItem C:\Data -Force | Select-Object Name,LinkType,Target</code></pre>
<div class="trap"><span class="label">对比</span><br>junction 与目录符号链接都保存"目标路径"，但 junction 只能指向本地目录，符号链接可指向文件或远程路径；两者都类似软链接，目标失效后成为悬空链接。NTFS 硬链接则必须同一卷、且不能对目录建立。</div>

<h3 class="sub">HarmonyOS · FAT / exFAT 的目录项</h3>
<p>在轻量设备的 FAT 文件系统中，目录同样是文件：其内容是一串 <strong>32 字节目录项</strong>，记录文件名、扩展名、属性、起始簇号与文件大小；长文件名由多个连续目录项保存。查找文件时顺序扫描目录项得到起始簇号，再顺着 FAT 表链读出后续簇。OpenHarmony 通过 HDF 块设备驱动访问存储介质，标准系统则沿用 Linux VFS 的 dentry 与路径解析机制，因此 <code>.</code>、<code>..</code> 相对路径与逐级名字解析的语义与 Linux 一致。</p>
<div class="note"><span class="label">原理串联</span><br>FAT 的"目录项 → 起始簇号 → FAT 链"正对应考纲里的"目录项 → inode → 数据块地址"；显式链接的 FAT 表既是文件物理结构，也兼任空闲簇管理（簇项为 0 表示空闲）。</div>

<h3 class="sub">Android · 沙箱目录与 FUSE 视图</h3>
<p>Android 沿袭 Linux 的目录模型：<code>/</code> 为根，<code>/system</code>、<code>/vendor</code>、<code>/data</code> 等分区在开机时挂载到全局目录树，<code>/data/data/包名</code> 是每个应用的私有目录，由 UID 和 SELinux 策略限制其他应用访问，这正是"目录项 + 权限位"机制的现实应用。底层 ext4/f2fs 为目录建立索引（如 ext4 的 htree），因此大目录按名查找不必线性扫描。用户看到的 <code>/sdcard</code> 则由 FUSE 守护进程提供：它把内部存储模拟成一个统一目录树，按应用身份过滤可见内容，实现分区存储（scoped storage），所以同一路径在不同应用中可能看到不同的目录集合。目录项中的"名字 → inode 号"模型在 FUSE 层之下依然成立。</p>

<h3 class="sub">macOS · 大小写策略与目录快照</h3>
<p>macOS 的 HFS+ 用 catalog B 树按名索引目录项，APFS 同样用 B 树结构维护目录；默认文件系统<strong>大小写不敏感</strong>（<code>File</code> 与 <code>file</code> 视为同名），也提供大小写敏感的可选变体，这一点与 Linux 默认大小写敏感不同，跨平台开发时容易踩坑。符号链接与普通文件硬链接都受支持，但不允许用户为目录建立硬链接。Time Machine 在 APFS 上依靠只读快照保存某一时刻的完整目录树：快照把当时的元数据与数据块冻结下来，后续修改走写时复制，既能快速备份，又不会因硬链接形成目录环。</p>
</div>
"""

BODIES["ch4-3"] = r"""
<div class="panel">
<h2 class="sec">文件系统实现 · 真实系统落地</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · ext4 超级块、位图与 VFS 四大对象</h3>
<p>ext4 格式化后把分区切成块组，<strong>组 0</strong> 含引导扇区、超级块与组描述符表；每组各有块位图、inode 位图、inode 表和数据区。超级块 <code>struct ext4_super_block</code> 保存块数、inode 数、空闲计数、块大小与魔数 <code>0xEF53</code>；空闲块与空闲 inode 分别由位图管理，分配路径（如 <code>ext4_new_blocks</code>、<code>ext4_free_blocks</code>）在位图中找 0 / 清 0，多块分配由 mballoc 完成。</p>
<p>VFS 的核心是四大对象：<code>struct super_block</code>（一个已挂载文件系统）、<code>struct inode</code>（一个文件）、<code>struct dentry</code>（一个目录项）、<code>struct file</code>（一次打开）。每类对象配一组操作函数表（<code>super_operations</code>、<code>inode_operations</code>、<code>dentry_operations</code>、<code>file_operations</code>），具体文件系统实现这些函数指针即可插入 VFS；注册入口是 <code>register_filesystem</code> 与 <code>struct file_system_type</code> 的 <code>.mount</code> 回调。</p>
<pre><code><span class="cm"># 查看布局、位图使用与挂载</span>
sudo dumpe2fs -h /dev/sda1   <span class="cm"># 超级块与块组概要</span>
lsblk                        <span class="cm"># 列出块设备与分区</span>
df -i                        <span class="cm"># inode 使用率，对应 inode 位图</span>
findmnt                      <span class="cm"># 查看挂载点与文件系统类型</span>
cat /proc/mounts             <span class="cm"># 内核维护的已挂载文件系统列表</span>
sudo mount /dev/sdb1 /mnt/usb  <span class="cm"># 挂载（成功后可用 df 看到）</span>
sudo umount /mnt/usb         <span class="cm"># 卸载</span></code></pre>
<div class="note"><span class="label">链路</span><br><code>mount</code> 触发内核的挂载流程，创建 <code>super_block</code> 与根 <code>dentry</code>，再把它们接到目录树的挂载点；此后访问该子树由 VFS 分派给 ext4 驱动。</div>

<h3 class="sub">Windows · NTFS 卷布局、$Bitmap 与卷装入点</h3>
<p>NTFS 卷的前部是引导扇区 <code>$Boot</code>，随后是系统文件：<code>$MFT</code>（主文件表）、<code>$MFTMirr</code>（MFT 镜像）、<code>$LogFile</code>（日志）、<code>$Volume</code>、<code>$AttrDef</code>、根目录 <code>.</code>、<strong><code>$Bitmap</code></strong>、<code>$BadClus</code> 等。其中 <code>$Bitmap</code> 的每一位对应一个簇，正是"位示图"管理空闲空间的真实落地；查询卷空闲空间可用 <code>FSCTL_GET_VOLUME_BITMAP</code> 控制码。Windows 没有 Unix 式的单一挂载树，而是给卷分配盘符或通过<strong>卷装入点</strong>挂到 NTFS 目录上，Win32 对应 <code>SetVolumeMountPoint</code> / <code>DeleteVolumeMountPoint</code>，内核侧由 I/O 管理器与文件系统驱动（<code>IoRegisterFileSystem</code>、<code>IRP_MJ_CREATE</code> 等）完成分派。</p>
<pre><code><span class="cm">:: CMD：卷布局 / 空间 / 挂载</span>
fsutil fsinfo ntfsinfo C:      <span class="cm"># MFT 起始簇、每簇扇区数等卷参数</span>
fsutil volume diskfree C:     <span class="cm"># 卷的总字节数与空闲字节数</span>
mountvol                      <span class="cm"># 查看 / 创建 / 删除卷装入点</span>
mountvol X: \\?\Volume{GUID}\ <span class="cm"># 把卷挂到盘符 X:</span>
<span class="cm">:: PowerShell：查看卷与空间</span>
Get-Volume | Select-Object DriveLetter,FileSystem,Size,SizeRemaining</code></pre>
<div class="trap"><span class="label">对照</span><br>Linux 的空闲管理用块位图 + inode 位图；NTFS 用 <code>$Bitmap</code> 位图按簇管理，并用 <code>$LogFile</code> 日志保证元数据一致性。两者都体现"位示图占用小、可快速查找"的考点。</div>

<h3 class="sub">HarmonyOS · HDF 块设备与 FAT/exFAT 挂载</h3>
<p>OpenHarmony 标准系统沿用 Linux VFS：存储驱动经 <strong>HDF</strong> 框架注册为块设备，文件系统（ext4 / f2fs / FAT / exFAT）通过标准 <code>mount</code> 接入全局目录树，<code>/proc/mounts</code> 同样可查看挂载表。轻量系统（LiteOS-M 类）使用 FAT 文件系统时，空闲空间由 FAT 表管理：<strong>簇项为 0 表示空闲</strong>，文件占用链首簇号写在目录项中，这正是"显式链接分配 + 空闲链表"的现实版本；若启用 exFAT，则改用位图与簇堆管理空闲空间，思路与 NTFS 的 <code>$Bitmap</code> 类似。</p>
<div class="note"><span class="label">一句话记忆</span><br>Linux 的 <code>mount</code> + VFS 四大对象、Windows 的卷装入点 + I/O 管理器、鸿蒙的 HDF 块设备 + FAT 挂载，都是把"具体实现"接到"统一文件视图"上的不同写法。</div>

<h3 class="sub">Android · 挂载命名空间与按文件加密</h3>
<p>Android 的 init 进程在启动阶段按 <code>fstab</code> 挂载各分区：<code>/system</code>、<code>/vendor</code> 等多为只读，<code>/data</code> 可写并存放应用数据；同时通过<strong>挂载命名空间</strong>为每个应用隔离可见的挂载点，这与 VFS"挂载即把文件系统接到目录树某节点"的模型一致。底层 ext4/f2fs 的超级块、位图与 inode 分配机制照常工作。在此基础上，FBE（文件级加密）把密钥按文件或目录粒度管理，DE 密钥用于开机即需访问的目录，CE 密钥与用户凭据绑定、解锁后才可用；未解锁时应用只能访问 DE 区，这正是直接启动（Direct Boot）的实现基础。用户可见的 <code>/sdcard</code> 则是 FUSE 挂载点，由守护进程在 VFS 之上补一层权限与视图转换。</p>

<h3 class="sub">macOS · APFS 容器、空间池与快照</h3>
<p>XNU 的 VFS 层与 Linux 思路相通：<code>mount</code> 结构对应超级块，<code>vnode</code> 对应 inode，<code>vnodeops</code> 对应 inode/file 操作表，磁盘管理工具只是把这些挂载操作包装成用户接口。HFS+ 用分配文件位图标记空闲块，并用目录 B 树完成名字解析。APFS 则把磁盘先组成<strong>容器</strong>，容器中可建多个卷，所有卷共享同一空闲空间池，避免了固定分区造成的空间浪费；元数据采用写时复制，更新时先写新块再原子切换指针，崩溃后仍能保持一致性。<strong>快照</strong>是 APFS 的关键能力：它记录某一时刻的元数据树，只读且可瞬时创建，Time Machine 借此保存历史版本，后续改动通过写时复制与旧快照分离。</p>
</div>
"""
