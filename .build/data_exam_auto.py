# -*- coding: utf-8 -*-

BODIES = {}

BODIES["ch1-1"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 4 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：操作系统概念</span>
</div>
<div class="exam-stem"><p>下列关于多任务操作系统的叙述中，正确的是（  ）。</p>
<p>Ⅰ.具有并发和并行的特点</p>
<p>Ⅱ.需要实现对共享资源的保护</p>
<p>Ⅲ.需要运行在多 CPU 的硬件平台上</p>
<p>A. 仅Ⅰ</p>
<p>B. 仅Ⅱ</p>
<p>C. 仅Ⅰ、Ⅱ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>多任务操作系统可以在同一时间内运行多个应用程序，故 Ⅰ 正确。多个任务必须互斥地访问共享资源，为达到这一目标必须对共享资源进行必要的保护，故 Ⅱ 正确。现代操作系统都是多任务的（主要特点是并发和并行），并不一定需要运行在多 CPU 的硬件上，单个 CPU 也可以满足要求，Ⅲ 错误。综上所述，Ⅰ、Ⅱ 正确，Ⅲ 错误，故选 C。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：操作系统概念</span>
</div>
<div class="exam-stem"><p>与单道程序系统相比，多道程序系统的优点是（  ）</p>
<p>Ⅰ.CPU 利用率高</p>
<p>Ⅱ.系统开销小</p>
<p>Ⅲ.系统吞吐量大</p>
<p>Ⅳ.I/O 设备利用率高</p>
<p>A. 仅Ⅰ、Ⅲ</p>
<p>B. 仅Ⅰ、Ⅳ</p>
<p>C. 仅Ⅱ 、Ⅲ</p>
<p>D. 仅Ⅰ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>多道程序系统通过组织作业（编码或数据）使 CPU 总有一个作业可执行，从而提高了 CPU 的利用率、系统吞吐量和 I/O 设备利用率，I、III、IV 是优点。但系统要付出额外的开销来组织作业和切换作业，II 错误。所以选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：操作系统概念</span>
</div>
<div class="exam-stem"><p>下列关于批处理系统的叙述中，正确的是（  ）</p>
<p>Ⅰ.批处理系统允许多个用户与计算机直接交互</p>
<p>Ⅱ.批处理系统分为单道批处理系统和多道批处理系统</p>
<p>Ⅲ.中断技术使得多道批处理系统的 I/O 设备可与 CPU 并行工作</p>
<p>A. 仅Ⅱ、Ⅲ</p>
<p>B. 仅Ⅱ</p>
<p>C. 仅Ⅰ、Ⅱ</p>
<p>D. 仅Ⅰ、Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察操作系统 发展历程。批处理系统中，作业执行时用户无法干预其运行，只能通过事先配置作业控制来间接干预，缺少交互能力，也因此才发展出分时系统，I 错误。批处理系统按发展历程又分为单道批处理系统、多道批处理系统，II 正确。多道程序设计技术允许同时把多个程序放入内存，并允许它们交替在 CPU 中运行，它们共享系统中的各种硬、软件资源，当 一道程序因 I/O 请求而暂停运行时，CPU 便立即转去运行另 一道程序，即多道批处理系统的 I/O 设备可与 CPU 并行工作，这都是借助于中断技术实现的，III 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：系统结构-并行性（单处理机）</span>
</div>
<div class="exam-stem"><p>单处理机系统中，可并行的是（）。</p>
<p>Ⅰ. 进程与进程  Ⅱ. 处理机与设备  Ⅲ. 处理机与通道  Ⅳ. 设备与设备</p>
<p>A. Ⅰ、Ⅱ、Ⅲ</p>
<p>B. Ⅰ、Ⅱ、Ⅳ</p>
<p>C. Ⅰ、Ⅲ、Ⅳ</p>
<p>D. Ⅱ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在单处理机系统（不包含多核的情况）中，同一时刻只能有一个进程占用处理机，因此进程之间不能并行执行。通道是独立于 CPU 的控制输入／输出的设备，两者可以并行，显然，设备与设备之间也是可以并行的。</p></div></div></details>
</div>
</div>"""

BODIES["ch1-2"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 3 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：操作系统概念</span>
</div>
<div class="exam-stem"><p>下列关于批处理系统的叙述中，正确的是（  ）</p>
<p>Ⅰ.批处理系统允许多个用户与计算机直接交互</p>
<p>Ⅱ.批处理系统分为单道批处理系统和多道批处理系统</p>
<p>Ⅲ.中断技术使得多道批处理系统的 I/O 设备可与 CPU 并行工作</p>
<p>A. 仅Ⅱ、Ⅲ</p>
<p>B. 仅Ⅱ</p>
<p>C. 仅Ⅰ、Ⅱ</p>
<p>D. 仅Ⅰ、Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察操作系统 发展历程。批处理系统中，作业执行时用户无法干预其运行，只能通过事先配置作业控制来间接干预，缺少交互能力，也因此才发展出分时系统，I 错误。批处理系统按发展历程又分为单道批处理系统、多道批处理系统，II 正确。多道程序设计技术允许同时把多个程序放入内存，并允许它们交替在 CPU 中运行，它们共享系统中的各种硬、软件资源，当 一道程序因 I/O 请求而暂停运行时，CPU 便立即转去运行另 一道程序，即多道批处理系统的 I/O 设备可与 CPU 并行工作，这都是借助于中断技术实现的，III 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：作业调度-多道批处理、计算与 I/O 重叠</span>
</div>
<div class="exam-stem"><p>一个多道批处理系统中仅有 P1 和 P2（补全）两个作业，P2（补全）比 P1（补全）晚 5ms 到达，它们的计算和 I/O 操作顺序如下：</p>
<p>P1（补全）：计算 60ms，I/O 80ms，计算 20ms</p>
<p>P2（补全）：计算 120ms，I/O 40ms，计算 40ms</p>
<p>若不考虑调度和切换时间，则完成两个作业需要的时间最少是（）。</p>
<p>A. 240ms</p>
<p>B. 260ms</p>
<p>C. 340ms</p>
<p>D. 360ms</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>由于 P2 比 P1 晚 5ms 到达，P1 先占用 CPU，作业运行的甘特图如下所示（原题配图）。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：系统结构-并行性（单处理机）</span>
</div>
<div class="exam-stem"><p>单处理机系统中，可并行的是（）。</p>
<p>Ⅰ. 进程与进程  Ⅱ. 处理机与设备  Ⅲ. 处理机与通道  Ⅳ. 设备与设备</p>
<p>A. Ⅰ、Ⅱ、Ⅲ</p>
<p>B. Ⅰ、Ⅱ、Ⅳ</p>
<p>C. Ⅰ、Ⅲ、Ⅳ</p>
<p>D. Ⅱ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在单处理机系统（不包含多核的情况）中，同一时刻只能有一个进程占用处理机，因此进程之间不能并行执行。通道是独立于 CPU 的控制输入／输出的设备，两者可以并行，显然，设备与设备之间也是可以并行的。</p></div></div></details>
</div>
</div>"""

BODIES["ch1-3"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 34 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：访存过程</span>
</div>
<div class="exam-stem"><p>下列因素中，影响请求分页系统有效（平均）访存时间的是（ ）。</p>
<p>Ⅰ. 缺页率</p>
<p>Ⅱ. 磁盘读写时间</p>
<p>Ⅲ. 内存访问时间</p>
<p>Ⅳ. 执行缺页处理程序的 CPU 时间</p>
<p>A. 仅Ⅱ、Ⅲ</p>
<p>B. 仅Ⅰ、Ⅳ</p>
<p>C. 仅Ⅰ、Ⅲ、Ⅳ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ和Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>I 影响缺页中断的频率，缺页率越高，平均访存时间越长；Ⅱ 和 Ⅳ 影响缺页中断的处理时 间，中断处理时间越长，平均访存时间越长；皿影响访问页表和访问目标物理地址的时间， 故Ⅰ、Ⅱ、Ⅲ 和Ⅳ 均正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：中断IO</span>
</div>
<div class="exam-stem"><p>下列与中断相关的操作中，由操作系统完成的是（）。</p>
<p>Ⅰ、保存被中断程序的中断点</p>
<p>Ⅱ、提供中断服务</p>
<p>Ⅲ、初始化中断向量表</p>
<p>Ⅳ、保存中断屏蔽字</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅰ、Ⅱ、Ⅳ</p>
<p>C. 仅Ⅲ、Ⅳ</p>
<p>D. 仅Ⅱ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>当 CPU 检测到中断信号后，由硬件自动保存被中断程序的断点（即程序计数器 PC）, I 错 误。之后，硬件找到该中断信号对应的中断向量，中断向量指明中断服务程序入口地址（各 中断向量统一存放在中断向量表中，该表由操作系统初始化，Ⅲ 正确）。接下来开始执行 中断服务程序，保存 PSW、保存中断屏蔽字、保存各通用寄存器的值，并提供与中断信号 对应的中断服务，中断服务程序属于操作系统内核，Ⅱ 和 Ⅳ 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件物理结构</span>
</div>
<div class="exam-stem"><p>下列选项中，支持文件长度可变、随机访问的磁盘存储空间分配方式是（ ）。</p>
<p>A. 索引分配</p>
<p>B. 链接分配</p>
<p>C. 连续分配</p>
<p>D. 动态分区分配</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>索引分配 支持变长的文件，同时可以随机访问文件的指定数据块，选项 A 正确。链接分配 不支持随机访问，需要依靠指针依次访问，选项 B 错误。连续分配的文件长度固定，不支持 可变文件长度（连续分配的文件长度虽然也可变，但是需大量移动数据，代价较大，相比之 下不太合适），选项 C 错误。动态分区分配是内存管理方式，不是磁盘空间的管理方式，选 项 D 错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：系统调用、用户态和内核态</span>
</div>
<div class="exam-stem"><p>下列关于系统调用的叙述中，正确的是（ ）。</p>
<p>Ⅰ.在执行系统调用服务程序的过程中，CPU 处于内核态</p>
<p>Ⅱ.操作系统通过提供系统调用避免用户程序直接访问外设</p>
<p>Ⅲ.不同的操作系统为应用程序提供了统一的系统调用接口</p>
<p>Ⅳ.系统调用是操作系统内核为应用程序提供服务的接口</p>
<p>A. 仅Ⅰ、Ⅳ</p>
<p>B. 仅Ⅱ、Ⅲ</p>
<p>C. 仅Ⅰ、Ⅱ、Ⅳ</p>
<p>D. Ⅰ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>用户可以在用户态调用操作系统的服务，但执行具体的系统调用服务程序是处于内核态的，Ⅰ正确：设备管理属于操作系统的职能之一，包括对输入/输出设备的分配、初始化、维护等，用户程序需要通过系统调用使用操作系统的设备管理服务，Ⅱ正确：操作系统不同，底层逻辑、实现方式均不相同，为应用程序提供的系统调用接口也不同，Ⅲ错误：系统调用是用户在程序中调用操作系统提供的子功能，Ⅳ正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：中断IO</span>
</div>
<div class="exam-stem"><p>定时器产生时钟中断后，由时钟中断服务程序更新的部分内容是（  ）。</p>
<p>Ⅰ.内核中时钟变量的值</p>
<p>Ⅱ.当前进程占用 CPU 的时间</p>
<p>Ⅲ.当前进程在时间片内的剩余执行时间</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅱ、Ⅲ</p>
<p>C. 仅Ⅰ、Ⅲ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>时钟中断的主要工作是处理和时间有关的信息以及决定是否执行调度程序，和时间有关的所有信息，包括系统时间、进程的时间片、延时、使用 CPU 的时间、各种定时器，故 Ⅰ、Ⅱ、Ⅲ 均正确，选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页表、地址翻译、中断IO</span>
</div>
<div class="exam-stem"><p>假定题 44 给出的计算机 M 采用二级分页虚拟存储管理方式，虚拟地址格式如下：</p>
<p>| 页目录号（10 位） | 页表索引（10 位） | 页内偏移量（12 位） |</p>
<p>请针对题 43 的函数 f1 和题 44 中的机器指令代码，回答下列问题。</p>
<p>(1) 函数 f1 的机器指令代码占多少页？</p>
<p>(2) 取第 1 条指令（push ebp）时，若在进行地址变换的过程中需要访问内存中的页目录和页表，则会分别访问它们各自的第几个表项（编号从 0 开始）？</p>
<p>(3) M 的 I/O 采用中断控制方式。若进程 P 在调用 f1 之前通过 scanf() 获取 n 的值，则在执行 scanf() 的过程中，进程 P 的状态会如何变化？CPU 是否会进入内核态？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）函数 1 的代码段中所有指令的虚拟地址的高 20 位相同，因此 1 的机器指令代码在同 一页中，仅占用 1 页。（1 分）页目录号用于寻找页目录的表项，该表项包含页表的位置。页表 索引用于寻找页表的表项，该表项包含页的位置。</p>
<p>2）push ebp 指令的虚拟地址的最高 10 位（页目录号）为 0000000001，中间 10 位（页 表索引）为 0000000001，所以，取该指令时访问了页目录的第 1 个表项，（1 分）在对应的页 表中访问了第 1 个表项。（1 分）</p>
<p>3）在执行 scanf0 的过程中，进程 P 因等待输入而从执行态变为阻塞态。（1 分）输入结束 时，P 被中断处理程序唤醒，变为就绪态。（1 分）P 被调度程序调度，变为运行态。（1 分）CPU 状态会从用户态变为内核态。（1 分）</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：DMA</span>
</div>
<div class="exam-stem"><p>系统将数据从磁盘读到内存的过程包括以下操作：</p>
<p>① DMA 控制器发出中断请求</p>
<p>② 初始化 DMA 控制器并启动磁盘</p>
<p>③ 从磁盘传输一块数据到内存缓冲区</p>
<p>④ 执行“DMA 结束”中断服务程序</p>
<p>正确的执行顺序是（ ）。</p>
<p>A. ③→①→②→④</p>
<p>B. ②→③→①→④</p>
<p>C. ②→①→③→④</p>
<p>D. ①→②→④→③</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在开始 DMA 传输时，主机向内存写入 DMA 命令块，向 DMA 控制器写入该命令块的地址，启动 I/O 设备。然后，CPU 继续其他工作，DMA 控制器则继续下去直接操作内存总线，将地址放到总线上开始传输。当整个传输完成后，DMA 控制器中断 CPU。因此执行顺序是 ②→③→①→④ 选 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：inode、文件链接</span>
</div>
<div class="exam-stem"><p>若文件 f1 的硬链接为 f2，两个进程分别打开 f1 和 f2，获得对应的文件描述符为 fd1 和 fd2，则下列叙述中，正确的是（ ）。</p>
<p>Ⅰ. f1 和 f2 的读写指针位置保持相同</p>
<p>Ⅱ. f1 和 f2 共享同一个内存索引结点</p>
<p>Ⅲ. fd1 和 fd2 分别指向各自的用户打开文件表中的一项</p>
<p>A. 仅Ⅲ</p>
<p>B. 仅Ⅱ、Ⅲ</p>
<p>C. 仅Ⅰ、Ⅱ</p>
<p>D. Ⅰ、Ⅱ和Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>背景知识：</p>
<p>硬链接：f1 和 f2 是同一个 inode 的两个目录项（即它们指向同一个文件的 inode），共享 相同的索引节点（inode） 和数据块。</p>
<p>打开文件的过程：</p>
<p>每个进程在打开文件时会创建：</p>
<p>一个对应的 用户级打开文件表项（即 fd 指向它）</p>
<p>用户打开文件表项再指向 系统级打开文件表项（Open File Table）</p>
<p>系统级表项包含文件的读写偏移量（读写指针）和对 inode 的引用</p>
<p>分析选项：</p>
<p>Ⅰ. f1 和 f2 的读写指针位置保持相同</p>
<p>❌ 错误。</p>
<p>虽然 f1 和 f2 是同一个文件（硬链接），但两个进程分别打开它们时，会在系统级打开文件表中生成两个不同的表项，每个表项维护独立的文件偏移量（读写指针），所以互不影响。</p>
<p>Ⅱ. f1 和 f2 共享同一个内存索引结点</p>
<p>✅ 正确。</p>
<p>硬链接的本质就是多个目录项共享同一个 inode。即使路径不同（f1 和 f2），它们最终指向的是同一个 inode。</p>
<p>Ⅲ. fd1 和 fd2 分别指向各自的用户打开文件表中的一项</p>
<p>✅ 正确。</p>
<p>每个进程维护自己的文件描述符表（用户级文件表），fd1 和 fd2 分别是两个不同进程打开文件得到的描述符，它们自然是指向各自进程的用户打开文件表项。</p>
<p>Ⅱ 和 Ⅲ 正确，因此，正确答案为 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度算法、时间片轮转</span>
</div>
<div class="exam-stem"><p>下列有关基于时间片的进程调度的叙述中，错误的是（ ）。</p>
<p>A. 时间片越短，进程切换的次数越多，系统开销也越大</p>
<p>B. 当前进程的时间片用完后，该进程状态由执行态变为阻塞态</p>
<p>C. 时钟中断发生后，系统会修改当前进程在时间片内的剩余时间</p>
<p>D. 影响时间片大小的主要因素包括响应时间、系统开销和进程数量等</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>进程切换带来系统开销，切换次数越多，开销越大，A 正确。当前进程的时间片用完后，它的状态由执行态变为就绪态，B 错误。时钟中断是系统中特定的周期性时钟节拍。操作系统通过它来确定时间间隔，实现时间的延时和任务的超时，C 正确。现代操作系统为了保证性能最优，通常根据响应时间、系统开销、进程数量、进程运行时间、进程切换开销等因素确定 时间片大小，D 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：系统调用</span>
</div>
<div class="exam-stem"><p>执行系统调用的过程包括如下主要操作：</p>
<p>①返回用户态        ②执行陷入（trap）指令</p>
<p>③传递系统调用参数  ④执行相应的服务程序</p>
<p>正确的执行顺序是（ ）。</p>
<p>A. ②→③→①→④</p>
<p>B. ②→④→③→①</p>
<p>C. ③→②→④→①</p>
<p>D. ③→④→②→①</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>执行 系统调用 的过程是这样的：正在运行的进程先传递系统调用参数，然后由 陷入指令 负责将用户态转化为内核态，并将返回地址压入堆栈以备后用，接下来 CPU 执行相应的内核态服务程序，最后返回用户态。所以 C 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 47 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：目录、外存空间管理</span>
</div>
<div class="exam-stem"><p>某磁盘文件系统使用链接分配方式组织文件，簇大小为 4KB。目录文件的每个目录项包括文件名和文件的第一个簇号，其他簇号存放在文件分配表 FAT 中。</p>
<p>(1) 假定目录树如下图所示，各文件占用的簇号及顺序如下表所示，其中 dir、dir1 是目录，file1、file2 是用户文件。请给出所有目录文件的内容。</p>
<p>[图表] dir dir1 file1 file2 文件名 簇号 dir 1 dir1 48 file1 100、106、108 file2 200、201、202</p>
<p>(2) 若 FAT 的每个表项仅存放簇号，占 2 个字节，则 FAT 的最大长度为多少字节？该文件系统支持的文件长度最大是多少？</p>
<p>(3) 系统通过目录文件和 FAT 实现对文件的按名存取，说明 file1 的 106、108 两个簇号分别存放在 FAT 的哪个表项中。</p>
<p>(4) 假设仅 FAT 和 dir 目录文件已读入内存，若需将文件 dir/dir1/file1 的第 5000 个字节读入内存，则要访问哪几个簇？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）两个目录文件 dir 和 dirl 的内容如下表所示。（3 分）</p>
<p>[图表] dir1 48 文件名 簇号 dir 目录文件 file1 100 文件名 簇号 dir1 目录文件 file2 200</p>
<p>【评分说明】每个目录项的内容正确给 1 分，共 3 分。</p>
<p>2）由于 FAT 的簇号为 2 个字节，即 16 比特，因此在 FAT 表中最多允许 2¹⁶（65536）个表项，一个 FAT 文件最多包含 2¹⁶（65536）个簇。FAT 的最大长度为 2¹⁶×2B=128KB。（1 分）文件的最大长度是 2¹⁶×4KB=256MB。（1 分）</p>
<p>【评分说明】若考生考虑到文件结束标志、坏块标志等，且答案正确，同样给分。</p>
<p>3）在 FAT 的每个表项中存放下一个簇号。file1 的簇号 106 存放在 FAT 的 100 号表项中，（1 分）簇号 108 存放在 FAT 的 106 号表项中。（1 分）</p>
<p>4）先在 dir 目录文件里找到 dir1 的簇号，然后读取 48 号簇，得到 dir1 目录文件，接着找到 file1 的第一个簇号，据此在 FAT 里查找 file1 的第 5000 个字节所在的簇号，最后访问磁盘中的该簇。因此，需要访问目录文件 dir1 所在的 48 号簇，（1 分）及文件 file1 的 106 号簇。（1 分）</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：硬件互斥指令</span>
</div>
<div class="exam-stem"><p>使用 TSL (Test and Set Lock) 指令实现进程互斥的伪代码如下所示。</p>
<p><code>`</code></p>
<p>do {</p>
<p>    ...</p>
<p>    while (TSL(&amp;lock));</p>
<p>    critical section;</p>
<p>    lock = FALSE;</p>
<p>    ...</p>
<p>} while (TRUE);</p>
<p><code>`</code></p>
<p>下列与该实现机制相关的叙述中，正确的是（ ）。</p>
<p>A. 退出临界区的进程负责唤醒阻塞态进程</p>
<p>B. 等待进入临界区的进程不会主动放弃 CPU</p>
<p>C. 上述伪代码满足“让权等待”的同步准则</p>
<p>D. while (TSL(&amp;lock)) 应在关中断状态下执行</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 硬件互斥，当进程退出临界区时置 lock 为 FALSE，会负责唤醒处于就绪状态的进程，A 错误。若等待进入临界区的进程会一直停留在执行 while(TSL(&amp;lock)) 的循环中，不会主动放弃 CPU, B 正确。让权等待，即当进程不能进入临界区时，应立即释放处理器，防止进程忙等待。通过 B 选项的分析中发现上述伪代码并不满足“让权等待”的同步准则，C 错误。若 while(TSL(&amp;lock)) 在关中断状态下执行，当 TSL(&amp;lock) 一直为 true 时，不再开中断，则系统可能会因此终止，D 错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：操作系统概念</span>
</div>
<div class="exam-stem"><p>下列关于批处理系统的叙述中，正确的是（  ）</p>
<p>Ⅰ.批处理系统允许多个用户与计算机直接交互</p>
<p>Ⅱ.批处理系统分为单道批处理系统和多道批处理系统</p>
<p>Ⅲ.中断技术使得多道批处理系统的 I/O 设备可与 CPU 并行工作</p>
<p>A. 仅Ⅱ、Ⅲ</p>
<p>B. 仅Ⅱ</p>
<p>C. 仅Ⅰ、Ⅱ</p>
<p>D. 仅Ⅰ、Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察操作系统 发展历程。批处理系统中，作业执行时用户无法干预其运行，只能通过事先配置作业控制来间接干预，缺少交互能力，也因此才发展出分时系统，I 错误。批处理系统按发展历程又分为单道批处理系统、多道批处理系统，II 正确。多道程序设计技术允许同时把多个程序放入内存，并允许它们交替在 CPU 中运行，它们共享系统中的各种硬、软件资源，当 一道程序因 I/O 请求而暂停运行时，CPU 便立即转去运行另 一道程序，即多道批处理系统的 I/O 设备可与 CPU 并行工作，这都是借助于中断技术实现的，III 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：用户态和内核态</span>
</div>
<div class="exam-stem"><p>假定下列指令已装入指令寄存器，则执行时不可能导致 CPU 从用户态变为内核态（系统态）的是（ ）。</p>
<p>A. DIV R0, R1; (R0)/(R1)→R0</p>
<p>B. INT n; 产生软中断</p>
<p>C. NOT R0; 寄存器 R0 的内容取非</p>
<p>D. MOV R0, addr; 把地址 addr 的内存数据放入寄存器 R0 中</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>考虑到部分指令可能出现异常（导致中断），从而转到 内核模式。指令 A 有除零异常的可能，指令 B 为中断指令，指令 D 有缺页异常的可能，指令 C 不会发生异常。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：寄存器类型、中断IO</span>
</div>
<div class="exam-stem"><p>处理外部中断时，应该由操作系统保存的是（ ）。</p>
<p>A. 程序计数器（PC）的内容</p>
<p>B. 通用寄存器的内容</p>
<p>C. 块表（TLB）中的内容</p>
<p>D. Cache 中的内容</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在 中断处理流程 中，PC 值由中断隐指令自动保存，而通用寄存器 内容由操作系统保存。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：文件物理结构</span>
</div>
<div class="exam-stem"><p>文件 F 由 200 条记录组成，记录从 1 开始编号。用户打开文件后，欲将内存中的一条记录插入文件 F 中，作为其第 30 条记录。请回答下列问题，并说明理由。</p>
<p>(1) 若文件系统采用连续分配方式，每个磁盘块存放一条记录，文件 F 存储区域前后均有足够的空闲磁盘空间，则完成上述插入操作最少需要访问多少次磁盘块？F 的文件控制块内容会发生哪些改变？</p>
<p>(2) 若文件系统采用链接分配方式，每个磁盘块存放一条记录和一个链接指针，则完成上述插入操作需要访问多少次磁盘块？若每个存储块大小为 1KB，其中 4B 存放链接指针，则该文件系统支持的文件最大长度是多少？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）系统采用顺序分配方式时，插入记录需要移动其他的记录块，整个文件共有 200 条记录，要插入新记录作为第 30 条，而存储区前后均有足够的磁盘空间，且要求最少的访问存储块数，则要把文件前 29 条记录前移，若算访盘次数移动一条记录读出和存回磁盘各是一次访盘，29 条记录共访盘 58 次，存回第 30 条记录访盘 1 次，共访盘 59 次。（1 分）</p>
<p>F 的文件控制区的起始块号和文件长度的内容会因此改变。（1 分）</p>
<p>2）文件系统采用链接分配方式时，插入记录并不用移动其他记录，只需找到相应的记录，修改指针即可。插入的记录为其第 30 条记录，那么 需要找到文件系统的第 29 块，一共需要访盘 29 次，然后把第 29 块的下块地址部分赋给新块，把新块存回内存会访盘 1 次，然后修改内存中第 29 块的下块地址字段，再存回磁盘（1 分），一共访盘 31 次。（1 分）</p>
<p>4 字节共 32 位，可以寻址 232=4G 块存储块，每块的大小为 1KB，即 1024B，其中下块地址部分占 4B，数据部分占 1020B，那么该系统的文件最大长度是 4G×1020B=4080GB。（2 分）</p>
<p>【评分说明】</p>
<p>①第 1 小题的第 2 小问，若答案中不包含文件的起始地址和文件大小，则不给分。</p>
<p>②若按 1024×232B=4096GB 计算最大长度，给 1 分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：页表</span>
</div>
<div class="exam-stem"><p>下列选项中，属于多级页表优点的是（ ）。</p>
<p>A. 加快地址变换速度</p>
<p>B. 减少缺页中断次数</p>
<p>C. 减少页表项所占字节数</p>
<p>D. 减少页表所占的连续内存空间</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>多级页表 不仅不会加快地址的变换速度，而且会因为增加更多的查表过程，使地址转换速度减慢；也不会减少缺页中断的次数，反而如果访问过程中多级的页表都不在内存中，会大大增加缺页的次数，也并不会减少页表项所占的字节数，而多级页表能够减少页表所占的连续内存空间，即当页表太大时，将页表再分级，可以把每张页表控制在一页之内，减少页表所占的连续内存空间，因此选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：用户态和内核态、陷阱指令</span>
</div>
<div class="exam-stem"><p>下列指令中，不能在用户态执行的是（ ）。</p>
<p>A. trap 指令</p>
<p>B. 跳转指令</p>
<p>C. 压栈指令</p>
<p>D. 关中断指令</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>trap 指令、跳转指令和压栈指令均可以在用户态执行，其中 trap 指令负责由用户态转换成为内核态，而关中断指令为特权指令，必须在核心态才能执行，选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：用户态和内核态、系统调用</span>
</div>
<div class="exam-stem"><p>下列选项中，会导致用户进程从用户态切换到内核态的操作是（ ）。</p>
<p>I. 整数除以零</p>
<p>II. sin() 函数调用</p>
<p>III. read 系统调用</p>
<p>A. 仅 I、II</p>
<p>B. 仅 I、III</p>
<p>C. 仅 II、III</p>
<p>D. I、II 和 III</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>需要在系统 内核态 执行的操作是整数除零操作（需要中断处理）和 read 系统调用函数，sin() 函数调用是在用户态下进行的。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：CHS地址、IO软件层次</span>
</div>
<div class="exam-stem"><p>用户程序发出磁盘 I/O 请求后，系统的处理流程是：用户程序→系统调用处理程序→设备驱动程序→中断处理程序。其中，计算数据所在磁盘的柱面号、磁头号、扇区号的程序是（ ）。</p>
<p>A. 用户程序</p>
<p>B. 系统调用处理程序</p>
<p>C. 设备驱动程序</p>
<p>D. 中断处理程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>计算磁盘号、磁头号和扇区号的工作是由 设备驱动程序 完成的。题中的功能因设备硬件的不同而不同，因此应由厂家提供的设备驱动程序实现。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度-调度时机</span>
</div>
<div class="exam-stem"><p>若某单处理器多进程系统中有多个就绪态进程，则下列关于处理机调度的叙述中，错误的是（）。</p>
<p>A. 在进程结束时能进行处理机调度</p>
<p>B. 创建新进程后能进行处理机调度</p>
<p>C. 在进程处于临界区时不能进行处理机调度</p>
<p>D. 在系统调用完成并返回用户态时能进行处理机调度</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>选项 A、B、D 显然是可以进行处理机调度的请况。对于 C，当进程处于临界区时，说明进程正在占用处理机，只要不破坏临界资源的使用规则，是不会影响处理机调度的。比如，通常访问的临界资源可能是慢速的外设（如打印机），如果在进程访问打印机时，不能进行处理机调度，那么系统的性能将是非常差的。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：系统调用-read 系统调用流程</span>
</div>
<div class="exam-stem"><p>若一个用户进程通过 read 系统调用读取一个磁盘文件中的数据，则下列关于此过程的叙述中，正确的是（）。</p>
<p>Ⅰ. 若该文件的数据不在内存中，则该进程进入睡眠等待状态</p>
<p>Ⅱ. 请求 read 系统调用会导致 CPU 从用户态切换到核心态</p>
<p>Ⅲ. read 系统调用的参数应包含文件的名称</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅰ、Ⅲ</p>
<p>C. 仅Ⅱ、Ⅲ</p>
<p>D. Ⅰ、Ⅱ和Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>对于 I，当所读文件的数据不在内存时，产生中断（缺页中断），原进程进入阻塞状态，直到所需数据从外存调入内存后，才将该进程唤醒。对于 II，read 系统调用通过陷入将 CPU 从用户态切换到核心态，从而获取操作系统提供的服务。对于Ⅲ，要读一个文件首先要用 open 系统调用打开该文件。open 中的参数包含文件的路径名与文件名，而 read 只需要使用 open 返回的文件描述符，并不使用文件名作为参数。read 要求用户提供三个输入参数：①文件描述符 fd；②buf 缓冲区首址；③传送的字节数 n。read 的功能是试图从 fd 所指示的文件中读入 n 个字节的数据，并将它们送至由指针 buf 所指示的缓冲区中。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：I/O 软件层次</span>
</div>
<div class="exam-stem"><p>操作系统的 I/O 子系统通常由四个层次组成，每一层明确定义了与邻近层次的接口。其合理的层次组织排列顺序是（）。</p>
<p>A. 用户级 I/O 软件、设备无关软件、设备驱动程序、中断处理程序</p>
<p>B. 用户级 I/O 软件、设备无关软件、中断处理程序、设备驱动程序</p>
<p>C. 用户级 I/O 软件、设备驱动程序、设备无关软件、中断处理程序</p>
<p>D. 用户级 I/O 软件、中断处理程序、设备无关软件、中断处理程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>设备管理软件一般分为以下层次：用户层、与设备无关的系统调用处理层、设备驱动程序以及中断处理程序。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：中断处理-程序状态字寄存器保护</span>
</div>
<div class="exam-stem"><p>中断处理和子程序调用都需要压栈以保护现场，中断处理一定会保存而子程序调用不需要保存其内容的是（）。</p>
<p>A. 程序计数器</p>
<p>B. 程序状态字寄存器</p>
<p>C. 通用数据寄存器</p>
<p>D. 通用地址寄存器</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>子程序调用只需保存程序断点，即该指令的下一条指令的地址；中断调用子程序不仅要保护断点（PC 的内容），而且要保护程序状态字寄存器的内容 PSW。在中断处理中，最重要的两个寄存器是 PC 和 PSWR。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：用户态与内核态-"发生"与"执行"的区别</span>
</div>
<div class="exam-stem"><p>下列选项中，不可能在用户态发生的事件是（）。</p>
<p>A. 系统调用</p>
<p>B. 外部中断</p>
<p>C. 进程切换</p>
<p>D. 缺页</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题关键是对"在用户态发生"（与上题的"执行"区分）的理解。</p>
<p>对于 A，系统调用是操作系统提供给用户程序的接口，系统调用发生在用户态，被调用程序在核心态下执行。</p>
<p>对于 B，外部中断是用户态到核心态的"门"，也发生在用户态，在核心态完成中断过程。</p>
<p>对于 C，进程切换属于系统调用执行过程中的事件，只能发生在核心态。</p>
<p>对于 D，缺页产生后，在用户态发生缺页中断，然后进入核心态执行缺页中断服务程序。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：内存管理-地址变换、链接阶段</span>
</div>
<div class="exam-stem"><p>在虚拟内存管理中，地址变换机构将逻辑地址变换为物理地址，形成该逻辑地址的阶段是（）。</p>
<p>A. 编辑</p>
<p>B. 编译</p>
<p>C. 链接</p>
<p>D. 装载</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>编译后的模块需要经过链接才能装载，而链接后形成的地址才是整个程序的完整逻辑地址空间。以 C 语言为例：C 语言经过预处理 (cpp)→编译 (ccl)→汇编 (as)→链接 (ld) 产生可执行文件。其中链接的前一步，产生了可重定位的二进制的目标文件。C 语言采用源文件独立编译的方法，如程序 main.c，file1.c, file2.c, file1.h, file2.h，在链接的前一步生成了 main.o, file1.o, file2.o，这些目标模块采用的逻辑地址都从 0 开始，但只是相对于该模块的逻辑地址。链接器将这三个文件，libc 和其他的库文件链接成一个可执行文件。链接阶段主要完成了重定位，形成整个程序的完整逻辑地址空间。</p>
<p>例如，file1.o 的逻辑地址为 01023，main.o 的逻辑地址为 01023，假设链接时将 file1.o 链接在 main.o 之后，则重定位之后 file1.o 对应的逻辑地址就应为 1024~2047。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：I/O 软件层次-磁盘 I/O 处理流程</span>
</div>
<div class="exam-stem"><p>用户程序发出磁盘 I/O 请求后，系统的正确处理流程是（）。</p>
<p>A. 用户程序→系统调用处理程序→中断处理程序→设备驱动程序</p>
<p>B. 用户程序→系统调用处理程序→设备驱动程序→中断处理程序</p>
<p>C. 用户程序→设备驱动程序→系统调用处理程序→中断处理程序</p>
<p>D. 用户程序→设备驱动程序→中断处理程序→系统调用处理程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>I/O 软件一般从上到下分为四个层次：用户层、与设备无关的软件层、设备驱动程序以及中断处理程序。与设备无关的软件层也就是系统调用的处理程序。</p>
<p>当用户使用设备时，首先在用户程序中发起一次系统调用，操作系统的内核接到该调用请求后请求调用处理程序进行处理，再转到相应的设备驱动程序，当设备准备好或所需数据到达后设备硬件发出中断，将数据按上述调用顺序逆向回传到用户程序中。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：用户态与内核态</span>
</div>
<div class="exam-stem"><p>下列选项中，在用户态执行的是（）。</p>
<p>A. 命令解释程序</p>
<p>B. 缺页处理程序</p>
<p>C. 进程调度程序</p>
<p>D. 时钟中断处理程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>缺页处理和时钟中断都属于中断，在内核态执行；进程调度是操作系统内核进程，无须用户干预，在核心态执行；命令解释程序属于命令接口，是四个选项中唯一能面对用户的，它在用户态执行。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页面置换-FIFO、CLOCK、地址翻译</span>
</div>
<div class="exam-stem"><p>设某计算机的逻辑地址空间和物理地址空间均为 64KB，按字节编址。若某进程最多需要 6 页（Page）数据存储空间，页的大小为 1KB，操作系统采用固定分配局部置换策略为此进程分配 4 个页框（Page Frame）。在时刻 260 前该进程访问情况见下表（访问位即使用位）（表格补全）：</p>
<div class="table-wrap"><table><thead><tr>
<th>页号</th><th>页框号</th><th>装入时刻</th><th>访问位</th>
</tr></thead><tbody>
<tr><td>0</td><td>7</td><td>130</td><td>1</td></tr>
<tr><td>1</td><td>4</td><td>230</td><td>1</td></tr>
<tr><td>2</td><td>2</td><td>200</td><td>1</td></tr>
<tr><td>3</td><td>9</td><td>160</td><td>1</td></tr>
</tbody></table></div>
<p>当该进程执行到时刻 260 时，要访问逻辑地址为 17CAH 的数据。请回答下列问题：</p>
<p>(1) 该逻辑地址对应的页号是多少？</p>
<p>(2) 若采用先进先出 (FIFO) 置换算法，该逻辑地址对应的物理地址？要求给出计算过程。</p>
<p>(3) 采用时钟 (CLOCK) 置换算法，该逻辑地址对应的物理地址是多少？要求给出计算过程（设搜索下一页的指针按顺时针方向移动，且指向当前 2 号页框，示意图如下：CLOCK 指针环绕 4 个页框，顺时针顺序为 2→4→7→9→2，初始指向 2 号页框）。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 17CAH = (0001 0111 1100 1010)₂。页面大小为 1KB = 2^10 B，页内偏移占 10 位，故高 6 位为页号，页号 = 5。</p>
<p>(2) FIFO：装入时刻最早的页是 0 号页（时刻 130），淘汰 0 号页，将 5 号页装入页框 7。物理地址 = (0001 1111 1100 1010)₂ = 1FCAH。</p>
<p>(3) CLOCK：初始指针指向 2 号页框，4 个页框的访问位均为 1。查找顺序为 2→4→7→9，各页框访问位依次清零；第 5 次查找指针回到 2 号页框，其访问位已为 0，故淘汰 2 号页，将 5 号页装入页框 2。物理地址 = (0000 1011 1100 1010)₂ = 0BCAH。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：I/O 管理-键盘输入与中断处理</span>
</div>
<div class="exam-stem"><p>本地用户通过键盘登录系统时，首先获得键盘输入信息的程序是（）。</p>
<p>A. 命令解释程序</p>
<p>B. 中断处理程序</p>
<p>C. 系统调用服务程序</p>
<p>D. 用户登录程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>键盘是典型的通过中断 I/O 方式工作的外设，当用户输入信息时，计算机响应中断并通过中断处理程序获得输入信息。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：操作系统接口-系统调用</span>
</div>
<div class="exam-stem"><p>下列选项中，操作系统提供给应用程序的接口是（）。</p>
<p>A. 系统调用</p>
<p>B. 中断</p>
<p>C. 库函数</p>
<p>D. 原语</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>操作系统提供的接口主要有两类：命令接口和系统调用。系统调用是能完成特定功能的子程序，当应用程序请求操作系统提供某种服务时，便调用具有相应功能的系统调用。库函数则是高级语言中提供的与系统调用对应的函数（也有些库函数与系统调用无关），目的是隐藏访管指令的细节，使系统调用更为方便、抽象。但要注意，库函数属于用户程序而非系统调用，是系统调用的上层。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：请求分页-TLB、缺页中断、LRU 置换、地址转换</span>
</div>
<div class="exam-stem"><p>请求分页管理系统中，假设某进程的页表内容如下表所示（补全）：</p>
<div class="table-wrap"><table><thead><tr>
<th>页号</th><th>页框（Page Frame）号</th><th>有效位（存在位）</th>
</tr></thead><tbody>
<tr><td>0</td><td>101H</td><td>1</td></tr>
<tr><td>1</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>254H</td><td>1</td></tr>
</tbody></table></div>
<p>页面大小为 4KB，一次内存的访问时间是 100ns，一次快表（TLB）的访问时间是 10ns，处理一次缺页的平均时间 10^8 ns（已含更新 TLB 和页表的时间），进程的驻留集大小固定为 2，采用最近最少使用置换算法 (LRU) 和局部淘汰策略。假设</p>
<p>① TLB 初始为空；</p>
<p>② 地址转换时先访问 TLB，若 TLB 未命中，再访问页表（忽略访问页表之后的 TLB 更新时间）；</p>
<p>③ 有效位为 0 表示页面不在内存，产生缺页中断，缺页中断处理后，返回到产生缺页中断的指令处重新执行。</p>
<p>设有虚地址访问序列 2362H、1565H、25A5H，请问：</p>
<p>(1) 依次访问上述三个虚地址，各需多少时间？给出计算过程。</p>
<p>(2) 基于上述访问序列，虚地址 1565H 的物理地址是多少？请说明理由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 页面大小为 4KB，即 2^12，页内地址占虚地址低 12 位，页号占高 4 位。</p>
<p>- 2362H：页号 P=2。访问快表 10ns（初始为空，未命中）→ 访问页表 100ns 得到页框号 254H → 合成物理地址 254362H 后访问主存 100ns，共 10ns+100ns+100ns = 210ns。</p>
<p>- 1565H：页号 P=1。访问快表 10ns 未命中 → 访问页表 100ns，有效位为 0，页面不在内存 → 缺页中断处理 10^8 ns → 重新访问快表 10ns 命中 → 合成物理地址后访问主存 100ns，共 10ns+100ns+10^8ns+10ns+100ns = 100 000 220ns。</p>
<p>- 25A5H：页号 P=2。访问快表 10ns，因之前访问过 2362H，快表中已有 2 号页表项，命中 → 合成物理地址 2545A5H → 访问主存 100ns，共 10ns+100ns = 110ns。</p>
<p>(2) 该进程驻留集大小为 2，访问 2362H 后驻留集中已有 0 号页与 2 号页。访问 1565H 需调入 1 号页，采用 LRU 算法且最近访问的是 2 号页，故淘汰 0 号页，将 1 号页装入页框 101H。合成的物理地址为 101565H。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：I/O 管理-逻辑设备名</span>
</div>
<div class="exam-stem"><p>程序员利用系统调用打开 I/O 设备时，通常使用的设备标识是（）。</p>
<p>A. 逻辑设备名</p>
<p>B. 物理设备名</p>
<p>C. 主设备号</p>
<p>D. 从设备号</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>设备管理具有设备独立性的特点，操作系统以系统调用方式来请求某类设备时，使用的是逻辑设备名。而在程序实际执行时，将逻辑设备名转换为对应的物理设备名。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件系统-软链接与硬链接（引用计数）</span>
</div>
<div class="exam-stem"><p>设文件 F1 的当前引用计数值为 1，先建立 F1 的符号链接（软链接）文件 F2，再建立 F1 的硬链接文件 F3，然后删除 F1。此时，F2 和 F3 的引用计数值分别是（）。</p>
<p>A. 0、1</p>
<p>B. 1、1</p>
<p>C. 1、2</p>
<p>D. 2、1</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>符号链接是一个单独的文件，创建时它的引用计数值为 1；建立硬链接时，源文件引用计数值加 1。删除文件时，删除操作对于符号链接是不可见的，这并不影响文件系统，当以后再通过符号链接访问时，发现文件不存在，直接删除符号链接；但对于硬链接则不可以直接删除，引用计数值减 1，若值不为 0，则不能删除此文件，因为还有其他硬链接指向此文件。</p>
<p>当建立 F2 时，F1 和 F2 的引用计数值都为 1。当再建立 F3 时，F1 和 F3 的引用计数值就都变成了 2。当后来删除 F1 时，F3 的引用计数值为 2-1 = 1，F2 的引用计数值一直不变。</p></div></div></details>
</div>
</div>"""

BODIES["ch1-4"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 2 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：系统引导流程</span>
</div>
<div class="exam-stem"><p>计算机开机后，操作系统最终被加载到（  ）。</p>
<p>A. BIOS</p>
<p>B. ROM</p>
<p>C. EPROM</p>
<p>D. RAM</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>此题为基本常识题，送分题。系统开机后，操作系统的程序会被自动加载到内存中的系统区，这段区域是 RAM。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：系统结构-并行性（单处理机）</span>
</div>
<div class="exam-stem"><p>单处理机系统中，可并行的是（）。</p>
<p>Ⅰ. 进程与进程  Ⅱ. 处理机与设备  Ⅲ. 处理机与通道  Ⅳ. 设备与设备</p>
<p>A. Ⅰ、Ⅱ、Ⅲ</p>
<p>B. Ⅰ、Ⅱ、Ⅳ</p>
<p>C. Ⅰ、Ⅲ、Ⅳ</p>
<p>D. Ⅱ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在单处理机系统（不包含多核的情况）中，同一时刻只能有一个进程占用处理机，因此进程之间不能并行执行。通道是独立于 CPU 的控制输入／输出的设备，两者可以并行，显然，设备与设备之间也是可以并行的。</p></div></div></details>
</div>
</div>"""

BODIES["ch2-1"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 12 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程概念</span>
</div>
<div class="exam-stem"><p>下列关于父进程与子进程的叙述中，错误的是（ ）。</p>
<p>A. 父进程与子进程可以并发执行</p>
<p>B. 父进程与子进程共享虚拟地址空间</p>
<p>C. 父进程与子进程有不同的进程控制块</p>
<p>D. 父进程与子进程不能同时使用同一临界资源</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>父进程与子进程 当然可以并发执行，选项 A 正确。父进程可与子进程共享一部分资源，但 不能共享虚拟地址空间，在创建子进程时，会为子进程分配资源，如虚拟地址空间等，选 项 B 错误。临界资源一次只能为一个进程所用，选项 D 正确。进程控制块 PCB 是进程存 在的唯一标志，每个进程都有自己的 PCB，选项 C 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程文件管理</span>
</div>
<div class="exam-stem"><p>若多个进程共享同一个文件 F，则下列叙述中，正确的是（ ）。</p>
<p>A. 各进程只能用“读”方式打开文件 F</p>
<p>B. 在系统打开文件表中仅有一个表项包含 F 的属性</p>
<p>C. 各进程的用户打开文件表中关于 F 的表项内容相同</p>
<p>D. 进程关闭 F 时，系统删除 F 在系统打开文件表中的表项</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>多个进程可同时以“读”或“写”方式打开文件，操作系统并不保证写操作的互斥性，进程可通过系统调用对文件加锁，保证互斥写（读者 - 写者问题），选项 A 错误。</p>
<p>整个系统只有一个 系统文件打开表，同一个文件打开多次只需改变引用计数，选项 B 正确。</p>
<p>用户进程的打开文件表关于同一个文件不一定相同，例如读写指针位置不一定相同，选项 C 错误。</p>
<p>进程关闭文件时，文件的引用计数减 1 , 引用计数变为 0 时才删除系统打开文件表中的表项，选项 D 错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程状态</span>
</div>
<div class="exam-stem"><p>下列选项中，可能将进程唤醒的事件是（ ）。</p>
<p>Ⅰ.I/O 结束</p>
<p>Ⅱ.某进程退出临界区</p>
<p>Ⅲ.当前进程的时间片用完</p>
<p>A. 仅Ⅰ</p>
<p>B. 仅Ⅲ</p>
<p>C. 仅Ⅰ、Ⅱ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>参考 进程状态转化，当被阻塞进程等待的某资源为可用时，进程将会被唤醒。I/O 结束后，等待该 I/O 结束而被阻塞的有关进程就会被唤醒，Ⅰ正确；某进程退出临界区后，之前因需要进入该临界区而被阻塞的有关进程就会被唤醒，Ⅱ正确，当前进程的时间片用完后进入就绪队列等待重新调度，优先级最高的进程将获得处理机资源从就绪态变成执行态，Ⅲ错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程状态</span>
</div>
<div class="exam-stem"><p>下列选项中，可能导致当前进程 P 阻塞的事件是（  ）。</p>
<p>Ⅰ.进程 P 申请临界资源</p>
<p>Ⅱ.进程 P 从磁盘读数据</p>
<p>Ⅲ.系统将 CPU 分配给高优先级的进程</p>
<p>A. 仅Ⅰ</p>
<p>B. 仅Ⅱ</p>
<p>C. 仅Ⅰ、Ⅱ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 进程的状态转化，进程等待某资源为可用（不包括处理机）或等待输入／输出完成均会进入阻塞状态，故 I、II 正确；III 中情况发生时，进程进入就绪状态，故 III 错误，答案选 C。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程和线程</span>
</div>
<div class="exam-stem"><p>属于同一进程的两个线程 thread1 和 thread2 并发执行，共享初值为 0 的全局变量 x。thread1 和 thread2 实现对全局变量 x 加 1 的机器级代码描述如下：</p>
<p><code>`</code></p>
<p>thread1</p>
<p>mov R1, x // (x) → R1</p>
<p>inc R1 // (R1) + 1 → R1</p>
<p>mov x, R1 // (R1) → x</p>
<p>thread2</p>
<p>mov R2, x // (x) → R2</p>
<p>inc R2 // (R2) + 1 → R2</p>
<p>mov x, R2 // (R2) → x</p>
<p><code>`</code></p>
<p>在所有可能的指令执行序列中，使 x 的值为 2 的序列个数是（）。</p>
<p>A. 1</p>
<p>B. 2</p>
<p>C. 3</p>
<p>D. 4</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>仔细阅读两个线程代码可知，threadl 和 thread2 均是对 x 进行加 1 操作，x 初始值为 0，若要使得最终 x = 2，只有先执行 thread1 再执行 thread2，或先执行 thread2 再执行 threadl，故只有 2 种可能，选 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度算法、时间片轮转</span>
</div>
<div class="exam-stem"><p>下列有关基于时间片的进程调度的叙述中，错误的是（ ）。</p>
<p>A. 时间片越短，进程切换的次数越多，系统开销也越大</p>
<p>B. 当前进程的时间片用完后，该进程状态由执行态变为阻塞态</p>
<p>C. 时钟中断发生后，系统会修改当前进程在时间片内的剩余时间</p>
<p>D. 影响时间片大小的主要因素包括响应时间、系统开销和进程数量等</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>进程切换带来系统开销，切换次数越多，开销越大，A 正确。当前进程的时间片用完后，它的状态由执行态变为就绪态，B 错误。时钟中断是系统中特定的周期性时钟节拍。操作系统通过它来确定时间间隔，实现时间的延时和任务的超时，C 正确。现代操作系统为了保证性能最优，通常根据响应时间、系统开销、进程数量、进程运行时间、进程切换开销等因素确定 时间片大小，D 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：处理机调度算法</span>
</div>
<div class="exam-stem"><p>某进程调度程序采用基于优先数 (priority) 的调度策略，即选择优先数最小的进程运行，进程创建时由用户指定一个 nice 作为静态优先数。为了动态调整优先数，引入运行时间 cpuTime 和等待时间 waitTime，初值均为 0。进程处于执行态时，cpuTime 定时加 1，且 waitTime 置 0；进程处于就绪态时，cpuTime 置 0，waitTime 定时加 1。请回答下列问题。</p>
<p>(1) 若调度程序只将 nice 的值作为进程的优先数，即 priority=nice，则可能会出现饥饿现象，为什么？</p>
<p>(2) 使用 nice、cpuTime 和 waitTime 设计一种动态优先数计算方法，以避免产生饥饿现象，并说明 waitTime 的作用。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）由于采用了静态优先数，当就绪队列中总有优先数较小的进程时，优先数较大的进程一直没有机会运行，因而会出现饥饿现象。（2 分）</p>
<p>2）优先数 priority 的计算公式为 priority = nice + k1 × cpuTime - k2 × waitTime，其中 k1 &gt; 0，k2 &gt; 0，用来分别调整 cpuTime 和 waitTime 在 priority 中所占的比例。（3 分）waitTime 可使长时间等待的进程优先数减少，从而避免出现饥饿现象。（1 分）</p>
<p>【评分说明】</p>
<p>①公式中包含 nice 给 1 分，利用 cpuTime 增大优先数给 1 分，利用 waitTime 减少优先数 给 1 分；部分正确，酌情给分。</p>
<p>②若考生给出包含 nice、cpuTime 和 waitTime 的其他合理的优先数计算方法，同样给分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程状态</span>
</div>
<div class="exam-stem"><p>下列选项中，会导致进程从执行态变为就绪态的事件是（  ）。</p>
<p>A. 执行 P(wait) 操作</p>
<p>B. 申请内存失败</p>
<p>C. 启动 I/O 设备</p>
<p>D. 被高优先级进程抢占</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>参考 状态转化，A、B 和 C 都 因为请求某一资源会进入阻塞态，而 D 只是被剥夺了处理机资源，进入就绪态，一 旦得到处理机即可运行。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程间通信</span>
</div>
<div class="exam-stem"><p>下列关于管道（Pipe）通信的叙述中，正确的是（  ）。</p>
<p>A. 一个管道可实现双向数据传输</p>
<p>B. 管道的容量仅受磁盘容量大小限制</p>
<p>C. 进程对管道进行读操作和写操作都可能被阻塞</p>
<p>D. 一个管道只能有一个读进程或一个写进程对其操作</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>管道 实际上是一种固定大小的缓冲区，管道对于管道两端的进程而言，就是一个文件，但它不是普通的文件，它不属于某种文件系统，而是自立门户，单独构成一种文件系统，并且只存在于内存中。它是一种 半双工 的进程通信机制：同一时刻只能有一个方向的数据流动，因此一个管道 不能 实现双向数据传输，要实现父子进程双向通信必须建立两个管道，选项 A 错误。管道的容量通常为内存中的一页，受内存大小限制而不是磁盘容量限制，选项 B 错误。当管道满时写进程会被阻塞，当管道空时读进程会被阻塞，读、写都可能阻塞，选项 C 正确。一个管道允许多个进程对其进行读或写（只需互斥访问），并不限定只能有一个读进程或一个写进程，选项 D 错误。因此选 C。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程状态</span>
</div>
<div class="exam-stem"><p>一个进程的读磁盘操作完成后，操作系统针对该进程必做的是（  ）。</p>
<p>A. 修改进程状态为就绪态</p>
<p>B. 降低进程优先级</p>
<p>C. 给进程分配用户内存空间</p>
<p>D. 增加进程时间片大小</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 状态种类，进程申请读磁盘操作的时候，因为要等待 I/O 操作完成，会把自身阻塞，此时进程就变为了阻塞状态，当 I/O 操作完成后，进程得到了想要的资源，就会从阻塞态转换到就绪态（这是操作系统的行为）。而降低进程优先级、分配用户内存空间和增加进程的时间片大小都不一定会发生，选 A。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程与线程-区别</span>
</div>
<div class="exam-stem"><p>下列关于进程和线程的叙述中，正确的是（）。</p>
<p>A. 不管系统是否支持线程，进程都是资源分配的基本单位</p>
<p>B. 线程是资源分配的基本单位，进程是调度的基本单位</p>
<p>C. 系统级线程和用户级线程的切换都需要内核的支持</p>
<p>D. 同一进程中的各个线程拥有各自不同的地址空间</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在引入线程后，进程依然还是资源分配的基本单位，线程是调度的基本单位，同一进程中的各个线程共享进程的地址空间。在用户级线程中，有关线程管理的所有工作都由应用程序完成，无须内核的干预，内核意识不到线程的存在。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程管理-进程创建</span>
</div>
<div class="exam-stem"><p>下列选项中，导致创建新进程的操作是（）。</p>
<p>I. 用户登录成功</p>
<p>II. 设备分配</p>
<p>III. 启动程序执行</p>
<p>A. 仅 I 和 II</p>
<p>B. 仅 II 和 III</p>
<p>C. 仅 I 和 III</p>
<p>D. I、II 和 III</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>引起进程创建的事件有：用户登录、作业调度、提供服务、应用请求等。I. 用户登录成功后，系统要为此创建一个用户管理的进程，包括用户桌面、环境等。所有的用户进程会在该进程下创建和管理。II. 设备分配是通过在系统中设置相应的数据结构实现的，不需要创建进程。III. 启动程序执行是典型的引起创建进程的事件。</p></div></div></details>
</div>
</div>"""

BODIES["ch2-2"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 13 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度算法</span>
</div>
<div class="exam-stem"><p>下列与进程调度有关的因素中，在设计多级反馈队列调度算法时需要考虑的是（ ）。</p>
<p>Ⅰ. 就绪队列的数量</p>
<p>Ⅱ. 就绪队列的优先级</p>
<p>Ⅲ. 各就绪队列的调度算法</p>
<p>Ⅳ. 进程在就绪队列间的迁移条件</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅲ、Ⅳ</p>
<p>C. 仅Ⅱ、Ⅲ、Ⅳ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ和Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>多级反馈队列 调度算法需要综合考虑优先级数量、优先级之间的转换规则等，就绪队列的 数量会影响长进程的最终完成时间，I 正确；就绪队列的优先级会影响进程执行的顺序，II 正确；各就绪队列的调度算法会影响各队列中进程的调度顺序，m 正确；进程在就绪队列 中的迁移条件会影响各进程在各队列中的执行时间，IV 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度算法</span>
</div>
<div class="exam-stem"><p>系统采用二级反馈队列调度算法进行进程调度。就绪队列 Q1 采用时间片轮转调度算法，时间片为 10ms；就绪队列 Q2 采用短进程优先调度算法；系统优先调度 Q1 队列中的进程，当 Q1 为空时系统才会调度 Q2 中的进程；新创建的进程首先进入 Q1;Q1 中的进程执行一个时间片后，若未结束，则转入 Q2。若当前 Q1，Q2 为空，系统依次创建进程 P1，P2 后即开始进程调度，P1,P2 需要的 CPU 时间分别为 30ms 和 20ms，则进程 P1，P2 在系统中的平均等待时间为（ ）。</p>
<p>A. 25ms</p>
<p>B. 20ms</p>
<p>C. 15ms</p>
<p>D. 10ms</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>参考 多级反馈队列。进程 P1、P2 依次创建后进入队列 Q1，根据时间片调度算法的规则，进程 P1、P2 将依次被分配 10ms 的 CPU 时间，两个进程分别执行完一个时间片后都会被转入队列 Q2，就绪队列 Q2 采用短进程优先调度算法，此时 P1 还需要 20ms 的 CPU 时间，P2 还需要 10ms 的 CPU 时间，所以 P2 会被优先调度执行，10ms 后进程 P2 执行完成，之后 P1 再调度执行，再过 20ms 后 P1 也执行完成。平均等待时间 = (P1 等待时间 + P2 等待时间) / 2 = (20 + 10) / 2 = 15。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度算法</span>
</div>
<div class="exam-stem"><p>某系统采用基于优先权的非抢占式进程调度策略，完成一次进程调度和进程切换的系统时间开销为 1us。在 T 时刻就绪队列中有 3 个进程 P1、P2 和 P3，其在就绪队列中的等待时间、需要的 CPU 时间和优先权如下表所示。若优先权值大的进程优先获得 CPU，从 T 时刻起系统开始进程调度，则系统的平均周转时间为（）。</p>
<div class="table-wrap"><table><thead><tr>
<th>进程</th><th>等待时间</th><th>需要的 CPU 时间</th><th>优先级</th>
</tr></thead><tbody>
<tr><td>P1</td><td>30us</td><td>12us</td><td>10</td></tr>
<tr><td>P2</td><td>15us</td><td>24us</td><td>30</td></tr>
<tr><td>P3</td><td>18us</td><td>36us</td><td>20</td></tr>
</tbody></table></div>
<p>A. 54us</p>
<p>B. 73us</p>
<p>C. 74us</p>
<p>D. 75us</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 非抢占式优先级调度，由优先权可知，进程的执行顺序为 P2 → P3 → P1。</p>
<p>P2 的周转时间：1 +15+24= 40μs</p>
<p>P3 的周转时间：18+1+24+1 +36= 80μs</p>
<p>P1 的周转时间：30+1+24 +1 +36+1 +12=105μs</p>
<p>平均周转时间： (40+80+105) /3= 225/3= 75μs, 故选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度算法、时间片轮转</span>
</div>
<div class="exam-stem"><p>下列有关基于时间片的进程调度的叙述中，错误的是（ ）。</p>
<p>A. 时间片越短，进程切换的次数越多，系统开销也越大</p>
<p>B. 当前进程的时间片用完后，该进程状态由执行态变为阻塞态</p>
<p>C. 时钟中断发生后，系统会修改当前进程在时间片内的剩余时间</p>
<p>D. 影响时间片大小的主要因素包括响应时间、系统开销和进程数量等</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>进程切换带来系统开销，切换次数越多，开销越大，A 正确。当前进程的时间片用完后，它的状态由执行态变为就绪态，B 错误。时钟中断是系统中特定的周期性时钟节拍。操作系统通过它来确定时间间隔，实现时间的延时和任务的超时，C 正确。现代操作系统为了保证性能最优，通常根据响应时间、系统开销、进程数量、进程运行时间、进程切换开销等因素确定 时间片大小，D 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度算法</span>
</div>
<div class="exam-stem"><p>假设 4 个作业到达系统的时刻和运行时间如下表所示。</p>
<div class="table-wrap"><table><thead><tr>
<th>作业</th><th>达到时刻 t</th><th>运行时间</th>
</tr></thead><tbody>
<tr><td>J1</td><td>0</td><td>3</td></tr>
<tr><td>J2</td><td>1</td><td>3</td></tr>
<tr><td>J3</td><td>1</td><td>2</td></tr>
<tr><td>J4</td><td>3</td><td>1</td></tr>
</tbody></table></div>
<p>系统在 t=2 时开始作业调度。若分别采用先来先服务和短作业优先调度算法，则选中的作业分别是（ ）。</p>
<p>A. J2、J3</p>
<p>B. J1、J4</p>
<p>C. J2、J4</p>
<p>D. J1、J3</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>先来先服务 是作业来得越早，优先级越高，因此会选择 J1。最短作业优先是作业运行时间越短，优先级越高，因此会选择 J3。所以 D 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：处理机调度算法</span>
</div>
<div class="exam-stem"><p>某进程调度程序采用基于优先数 (priority) 的调度策略，即选择优先数最小的进程运行，进程创建时由用户指定一个 nice 作为静态优先数。为了动态调整优先数，引入运行时间 cpuTime 和等待时间 waitTime，初值均为 0。进程处于执行态时，cpuTime 定时加 1，且 waitTime 置 0；进程处于就绪态时，cpuTime 置 0，waitTime 定时加 1。请回答下列问题。</p>
<p>(1) 若调度程序只将 nice 的值作为进程的优先数，即 priority=nice，则可能会出现饥饿现象，为什么？</p>
<p>(2) 使用 nice、cpuTime 和 waitTime 设计一种动态优先数计算方法，以避免产生饥饿现象，并说明 waitTime 的作用。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）由于采用了静态优先数，当就绪队列中总有优先数较小的进程时，优先数较大的进程一直没有机会运行，因而会出现饥饿现象。（2 分）</p>
<p>2）优先数 priority 的计算公式为 priority = nice + k1 × cpuTime - k2 × waitTime，其中 k1 &gt; 0，k2 &gt; 0，用来分别调整 cpuTime 和 waitTime 在 priority 中所占的比例。（3 分）waitTime 可使长时间等待的进程优先数减少，从而避免出现饥饿现象。（1 分）</p>
<p>【评分说明】</p>
<p>①公式中包含 nice 给 1 分，利用 cpuTime 增大优先数给 1 分，利用 waitTime 减少优先数 给 1 分；部分正确，酌情给分。</p>
<p>②若考生给出包含 nice、cpuTime 和 waitTime 的其他合理的优先数计算方法，同样给分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度概念</span>
</div>
<div class="exam-stem"><p>某单 CPU 系统中有输入和输出设备各 1 台，现有 3 个并发执行的作业，每个作业的输入、计算和输出时间均分别为 2ms，3ms 和 4ms，且都按输入、计算和输出的顺序执行，则执行完 3 个作业需要的时间最少是（）。</p>
<p>A. 15ms</p>
<p>B. 17ms</p>
<p>C. 22ms</p>
<p>D. 27ms</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>这类调度题目最好画图。因 CPU、输入设备、输出设备都只有一个，因此各操作步骤不能重叠，画出运行时的甘特图后就能清楚地看到不同作业间的时序关系，如下表所示。</p>
<p>[图表] 作业\时间 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 1 2 3 输入 计算 输出 17 输入 计算 输出 输入 计算 输出</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度算法</span>
</div>
<div class="exam-stem"><p>下列调度算法中，不可能导致饥饿现象的是（ ）。</p>
<p>A. 时间片轮转</p>
<p>B. 静态优先数调度</p>
<p>C. 非抢占式短作业优先</p>
<p>D. 抢占式短作业优先</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>采用 静态优先级调度 时，当系统总是出现优先级高的任务时，优先级低的任务会总是得不到处理机而产生饥饿现象；短任务优先调度不管是抢占式或是非抢占的，当系统总是出现新来的短任务时，长任务会总是得不到处理机，产生饥饿现象，因此 B、C、D 都错误，选 A。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度概念</span>
</div>
<div class="exam-stem"><p>某系统正在执行三个进程 P1 、 P2 和 P3 ，各进程的计算 (CPU) 时间和 I/O 时间比例如下表所示。</p>
<p>进程计算时间I/O 时间P190%10%P250%50%P315%85%</p>
<p>为提高系统资源利用率，合理的进程优先级设置应为（ ）。</p>
<p>A. P 1 ​ &gt; P 2 ​ &gt; P 3 ​</p>
<p>B. P 3 ​ &gt; P 2 ​ &gt; P 1 ​</p>
<p>C. P 2 ​ &gt; P 1 ​ = P 3 ​</p>
<p>D. P 1 ​ &gt; P 2 ​ = P 3 ​</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>为了合理地设置进程优先级，应该将进程的 CPU 时间和 I/0 时间做综合考虑，对千 CPU 占用时间较少而 I/O 占用时间较多的进程，优先调度能让 I/O 更早地得到使用，提高了系统的资源利用率，显然应该具有更高的优先级。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度-调度时机</span>
</div>
<div class="exam-stem"><p>若某单处理器多进程系统中有多个就绪态进程，则下列关于处理机调度的叙述中，错误的是（）。</p>
<p>A. 在进程结束时能进行处理机调度</p>
<p>B. 创建新进程后能进行处理机调度</p>
<p>C. 在进程处于临界区时不能进行处理机调度</p>
<p>D. 在系统调用完成并返回用户态时能进行处理机调度</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>选项 A、B、D 显然是可以进行处理机调度的请况。对于 C，当进程处于临界区时，说明进程正在占用处理机，只要不破坏临界资源的使用规则，是不会影响处理机调度的。比如，通常访问的临界资源可能是慢速的外设（如打印机），如果在进程访问打印机时，不能进行处理机调度，那么系统的性能将是非常差的。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程调度-高响应比优先（短任务优先与饥饿）</span>
</div>
<div class="exam-stem"><p>下列选项中，满足短任务优先且不会发生饥饿现象的调度算法是（）。</p>
<p>A. 先来先服务</p>
<p>B. 高响应比优先</p>
<p>C. 时间片轮转</p>
<p>D. 非抢占式短任务优先</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>最高响应比优先是一种综合考虑任务长度和等待时间的调度算法，响应比＝（等待时间＋执行时间）／执行时间。高响应比优先算法在等待时间相同的情况下，作业执行时间越短则响应比越高，满足短任务优先。随着长任务的等待时间增加，响应比也会变大，执行机会也就增大，所以不会发生饥饿现象。先来先服务和时间片轮转不符合短任务优先，非抢占式短任务优先会产生饥饿现象。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程调度-优先级调整时机</span>
</div>
<div class="exam-stem"><p>下列选项中，降低进程优先级的合理时机是（）。</p>
<p>A. 进程时间片用完</p>
<p>B. 进程刚完成 I/O 操作，进入就绪队列</p>
<p>C. 进程长期处于就绪队列</p>
<p>D. 进程从就绪状态转为运行状态</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>进程时间片用完，可降低其优先级以让别的进程被调度进入执行状态。B 选项中进程刚完成 I/O，进入就绪队列等待被处理机调度，为了让其尽快处理 I/O 结果，故应提高优先权。C 选项中进程长期处于就绪队列，为不至于产生饥饿现象，也应适当提高优先级。D 选项中进程的优先级不应该在此时降低，而应在时间片用完后再降低。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程调度-高响应比优先</span>
</div>
<div class="exam-stem"><p>下列进程调度算法中，综合考虑进程等待时间和执行时间的是（）。</p>
<p>A. 时间片轮转调度算法</p>
<p>B. 短进程优先调度算法</p>
<p>C. 先来先服务调度算法</p>
<p>D. 高响应比优先调度算法</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在最高响应比优先算法中，选出响应比最高的进程投入执行，响应比 R 定义如下：响应比 R = (等待时间＋执行时间) / 执行时间。它综合考虑了每个进程的等待时间和执行时间，对于同时到达的长进程和短进程，短进程会优先执行，以提高系统吞吐量；而长进程的响应比可以随等待时间的增加而提高，不会产生进程无法调度的情况。</p></div></div></details>
</div>
</div>"""

BODIES["ch2-3"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 18 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：同步问题设计</span>
</div>
<div class="exam-stem"><p>现有 5 个操作 A、B、C、D 和 E，操作 C 必须在 A 和 B 完成后执行，操作 E 必须在 C 和 D 完成后执行，请使用信号量的 wait()、signal() 操作（P、V 操作）描述上述操作之间的同步关系，并说明所用信号量及其初值。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题要求实现操作的先后顺序，没有互斥关系，是一个简单的同步问题。</p>
<p>本题虽然有 5 个操作，但是只有 4 个同步关系，因此分别设置信号量 SAC、SBC、SCE 和 SDE 对应 4 个同步关系。</p>
<p><code>`</code></p>
<p>semaphore SAC = 0; // 实现 A 是 C 的前驱关系</p>
<p>semaphore SBC = 0; // 实现 B 是 C 的前驱关系</p>
<p>semaphore SCE = 0; // 实现 C 是 E 的前驱关系</p>
<p>semaphore SDE = 0; // 实现 D 是 E 的前驱关系</p>
<p>A() {</p>
<p>操作A;</p>
<p>V(SAC);</p>
<p>}</p>
<p>B() {</p>
<p>操作B;</p>
<p>V(SBC);</p>
<p>}</p>
<p>C() {</p>
<p>P(SAC);</p>
<p>P(SBC);</p>
<p>操作C;</p>
<p>V(SCE);</p>
<p>}</p>
<p>D() {</p>
<p>操作D;</p>
<p>V(SDE);</p>
<p>}</p>
<p>E() {</p>
<p>P(SCE);</p>
<p>P(SDE);</p>
<p>操作E;</p>
<p>}</p>
<p><code>`</code></p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：同步原则</span>
</div>
<div class="exam-stem"><p>下列准则中，实现临界区互斥机制必须遵循的是（ ）。</p>
<p>Ⅰ、两个进程不能同时进入临界区</p>
<p>Ⅱ、允许进程访问空闲的临界资源</p>
<p>Ⅲ、进程等待进入临界区的时间是有限的</p>
<p>Ⅳ、不能进入临界区的执行态进程立即放弃 CPU</p>
<p>A. 仅Ⅰ、Ⅳ</p>
<p>B. 仅Ⅱ、Ⅲ</p>
<p>C. 仅Ⅰ、Ⅱ、Ⅲ</p>
<p>D. 仅Ⅰ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>实现临界区互斥需满足多个 同步原则。“忙则等待”准则，即两个进程不能同时访问临界区，Ⅰ 正确。 “空闲让进”准则，若临界区空闲，则允许其他进程访问，Ⅱ 正确。 “有限等待” 准则，即进程应该在有限时间内访问临界区，Ⅲ 正确。Ⅰ、Ⅱ 和 Ⅲ 是互斥机制必须遵循的 原则。Ⅳ 是“让权等待”准则，不一定非得实现，如皮特森算法。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 43 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：同步问题设计</span>
</div>
<div class="exam-stem"><p>有 n（n ≥ 3）位哲学家围坐在一张圆桌边，每位哲学家交替地就餐和思考。在圆桌中心有 m（m ≥ 1）个碗，每两位哲学家之间有一根筷子。每位哲学家必须取到一个碗和两侧的筷子后，才能就餐，进餐完毕，将碗和筷子放回原位，并继续思考。为使尽可能多的哲学家同时就餐，且防止出现死锁现象，请使用信号量的 P、V 操作（wait()、signal() 操作）描述上述过程中的互斥与同步，并说明所用信号量及初值的含义。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>回顾传统的哲学家就餐问题，假设餐桌上有 n 个哲学家、根筷子，那么可以用这种方法避免死锁：限制至多允许 n-1 个哲学家同时“抢”筷子，那么至少会有 1 个哲学家可以获得两根筷子并顺利进餐，于是不可能发生死锁的情况。</p>
<p>本题可以用碗这个限制资源来避免死锁：当碗的数量 m 小于哲学家的数量 n 时，可以直接让碗的资源量等于 m，确保不会出现所有哲学家都拿一侧筷子而无限等待另一侧筷子进而造成死锁的情况；当碗的数量大于等于哲学家的数量时，为了让碗起到同样的限制效果，我们让碗的资源量等于 -1，这样就能保证最多只有 n-1 个哲学家同时进餐，所以得到碗的资源量为 min{n-1, m}。在进 PV 操作时，碗的资源量起限制哲学家取筷子的作用，所以需要先对碗的资源量进行 P 操作。具体过程如下：</p>
<p><code>`</code></p>
<p>// 限制哲学家能同时拿到盘子的数量</p>
<p>semaphore fork[n] = {1};</p>
<p>// 并发盘子数量 &lt; n</p>
<p>semaphore plate = min(m, n-1);</p>
<p>philosopher(int i) {</p>
<p>while (1) {</p>
<p>think();</p>
<p>P(plate);</p>
<p>P(fork[i]);</p>
<p>P(fork[(i + 1) % n]);</p>
<p>eat();</p>
<p>V(fork[i]);</p>
<p>V(fork[(i + 1) % n]);</p>
<p>V(plate);</p>
<p>}</p>
<p>}</p>
<p><code>`</code></p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：硬件互斥指令、信号量</span>
</div>
<div class="exam-stem"><p>在下列同步机制中，可以实现让权等待的是（ ）。</p>
<p>A. Peterson 方法</p>
<p>B. swap 指令</p>
<p>C. 信号量方法</p>
<p>D. TestAndSet 指令</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>硬件方法实现进程同步需要通过 自旋锁，不能实现让权等待，故 B、D 错误；Peterson 算法满足有限等待但不满足让权等待，故 A 错误；记录型信号量由千引入阻塞机制，消除了不让权等待的情况，故 C 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：管程、条件变量</span>
</div>
<div class="exam-stem"><p>若 x 是管程内的条件变量，则当进程执行 x.wait() 时所做的工作是（）。</p>
<p>A. 实现对变量 x 的互斥访问</p>
<p>B. 唤醒一个在 x 上阻塞的进程</p>
<p>C. 根据 x 的值判断该进程是否进入阻塞态</p>
<p>D. 阻塞该进程，并将之插入 x 的阻塞队列中</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>条件变量 是 管程 内部说明和使用的一种特殊变量，其作用类似于信号量机制中的信号量，都是用于实现进程同步的。需要注意的是，在同一时刻，管程中只能有一个进程在执行。如果进程 A 执行了 x.wait() 操作，那么该进程会阻塞，并挂到条件变量 x 对应的阻塞队列上。这样，管程的使用权被释放，就可以有另一个进程进入管程。如果进程 B 执行了 x.signal() 操作，那么会唤醒 x 对应的阻塞队列队头进程。在 Pascal 语言的管程中，规定只有一个进程要离开管程时才能调用 signal() 操作。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：信号量</span>
</div>
<div class="exam-stem"><p>某进程中有 3 个并发执行的线程 thread1、thread2、thread3，其伪代码如下所示。</p>
<p><code>`</code>c</p>
<p>//复数的结构类型定义</p>
<p>typedef struct</p>
<p>{</p>
<p>float a;</p>
<p>float b;</p>
<p>} cnum;</p>
<p>//全局变量</p>
<p>cnum x,y,z;</p>
<p>//计算两个复数之和</p>
<p>cnum add(cnum p,cnum q)</p>
<p>{</p>
<p>cnum s;</p>
<p>s.a=p.a+q.a;</p>
<p>s.b=p.b+q.b;</p>
<p>return s;</p>
<p>}</p>
<p>thread1</p>
<p>{</p>
<p>cnum w;</p>
<p>w=add(x,y);</p>
<p>...</p>
<p>}</p>
<p>thread2</p>
<p>{</p>
<p>cnum w;</p>
<p>w=add(y,z);</p>
<p>...</p>
<p>}</p>
<p>thread3</p>
<p>{</p>
<p>cnum w;</p>
<p>w.a=1;</p>
<p>w.b=2;</p>
<p>z=add(z,w);</p>
<p>y=add(y,w);</p>
<p>...</p>
<p>}</p>
<p><code>`</code></p>
<p>请添加必要的信号量和 P、V（或 wait()、signal()）操作，要求确保线程互斥访问临界资源，并且最大程度地并发执行。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>先找出线程对在各个变量上的互斥、并发关系。如果是一读一写或两个都是写，那么这就是互斥关系。每一个互斥关系都需要一个信号量进行调节。</p>
<p><code>`</code></p>
<p>// 冲突：</p>
<p>// t1 和 t3 关于 y 有读写冲突</p>
<p>// t2 和 t3 关于 y, z 都有读写冲突</p>
<p>// 解决 t1 和 t3 关于 y 读写冲突</p>
<p>semaphore y_mutex1 = 1;</p>
<p>semaphore y_mutex2 = 1;</p>
<p>semaphore z_mutex = 1;</p>
<p>// 全局变量 x y z</p>
<p>cnum x, y, z;</p>
<p>thread1()</p>
<p>{</p>
<p>cnum w;</p>
<p>// 读 x, y</p>
<p>P(y_mutex1);</p>
<p>w = add(x, y);</p>
<p>V(y_mutex1);</p>
<p>// ...</p>
<p>}</p>
<p>thread2()</p>
<p>{</p>
<p>cnum w;</p>
<p>// 读 y, z</p>
<p>P(z_mutex);</p>
<p>P(y_mutex2);</p>
<p>w = add(y, z);</p>
<p>V(y_mutex2);</p>
<p>V(z_mutex);</p>
<p>// ...</p>
<p>}</p>
<p>thread3()</p>
<p>{</p>
<p>cnum w;</p>
<p>w.a = 1;</p>
<p>w.b = 1;</p>
<p>// 写 z</p>
<p>P(z_mutex);</p>
<p>z = add(z, w);</p>
<p>V(z_mutex);</p>
<p>// 写 y</p>
<p>P(y_mutex1);</p>
<p>P(y_mutex2);</p>
<p>y = add(y, w);</p>
<p>V(y_mutex2);</p>
<p>V(y_mutex1);</p>
<p>// ...</p>
<p>}</p>
<p><code>`</code></p>
<p>【评分标准】</p>
<p>① 各线程与变量之间的互斥、并发情况及相应评分见下表。</p>
<div class="table-wrap"><table><thead><tr>
<th>变量/线程对</th><th>thread1 和 thread2</th><th>thread2 和 thread3</th><th>thread3 和 thread4</th><th>给分</th>
</tr></thead><tbody>
<tr><td>x</td><td>不共享</td><td>不共享</td><td>不共享</td><td>1 分</td></tr>
<tr><td>y</td><td>同时读</td><td>读写互斥</td><td>读写互斥</td><td>3 分</td></tr>
<tr><td>z</td><td>不共享</td><td>读写互斥</td><td>不共享</td><td>1 分</td></tr>
</tbody></table></div>
<p>② 考生仅使用一个互斥信号量，互斥代码部分的得分最多给 2 分。</p>
<p>③ 答案部分正确，酌情给分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：管程</span>
</div>
<div class="exam-stem"><p>下列关于管程的叙述中，错误的是（ ）。</p>
<p>A. 管程只能用于实现进程的互斥</p>
<p>B. 管程是由编程语言支持的进程同步机制</p>
<p>C. 任何时候只能有一个进程在管程中执行</p>
<p>D. 管程中定义的变量只能被管程内的过程访问</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>管程 是由一组数据以及定义在这组数据之上的对这组数据的操作组成的软件模块，这组操作能初始化并改变管程中的数据和同步进程。管程不仅能实现进程间的互斥，而且能实现进程间的同步，故 A 错误、B 正确。管程具有特性：①局部于管程的数据只能被局部于管程内的过程所访问；②一个进程只有通过调用管程内的过程才能进入管程访问共享数据；③每次仅允许一个进程在管程内执行某个内部过程，故 C 和 D 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程的互斥</span>
</div>
<div class="exam-stem"><p>进程 P1 和 P2 均包含并发执行的线程，部分伪代码描述如下所示。</p>
<p>进程 P1</p>
<p><code>`</code></p>
<p>int x = 0;</p>
<p>Thread1()</p>
<p>{</p>
<p>    int a;</p>
<p>    a = 1; x += 1;</p>
<p>}</p>
<p>Thread2()</p>
<p>{</p>
<p>    int a;</p>
<p>    a = 2; x += 2;</p>
<p>}</p>
<p><code>`</code></p>
<p>进程 P2</p>
<p><code>`</code></p>
<p>int x = 0;</p>
<p>Thread3()</p>
<p>{</p>
<p>    int a;</p>
<p>    a = x; x += 3;</p>
<p>}</p>
<p>Thread4()</p>
<p>{</p>
<p>    int b;</p>
<p>    b = x; x += 4;</p>
<p>}</p>
<p><code>`</code></p>
<p>下列选项中，需要互斥执行的操作是（ ）。</p>
<p>A. a=1 与 a=2</p>
<p>B. a=x 与 b=x</p>
<p>C. x+=1 与 x+=2</p>
<p>D. x+=1 与 x+=3</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>P1 中对 a 进行赋值，并不影响最终的结果，故 a = l 与 a = 2 不需要互斥执行；a = x 与 b = x 执行先后不影响 a 与 b 的结果，无须互斥执行；x+=1 与 x+=2 执行先后会影响 x 的结果，需要互斥执行；P1 中的 x 和 P2 中的 x 是不同范围中的 X，互不影响，不需要互斥执行。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：硬件互斥指令</span>
</div>
<div class="exam-stem"><p>使用 TSL (Test and Set Lock) 指令实现进程互斥的伪代码如下所示。</p>
<p><code>`</code></p>
<p>do {</p>
<p>    ...</p>
<p>    while (TSL(&amp;lock));</p>
<p>    critical section;</p>
<p>    lock = FALSE;</p>
<p>    ...</p>
<p>} while (TRUE);</p>
<p><code>`</code></p>
<p>下列与该实现机制相关的叙述中，正确的是（ ）。</p>
<p>A. 退出临界区的进程负责唤醒阻塞态进程</p>
<p>B. 等待进入临界区的进程不会主动放弃 CPU</p>
<p>C. 上述伪代码满足“让权等待”的同步准则</p>
<p>D. while (TSL(&amp;lock)) 应在关中断状态下执行</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 硬件互斥，当进程退出临界区时置 lock 为 FALSE，会负责唤醒处于就绪状态的进程，A 错误。若等待进入临界区的进程会一直停留在执行 while(TSL(&amp;lock)) 的循环中，不会主动放弃 CPU, B 正确。让权等待，即当进程不能进入临界区时，应立即释放处理器，防止进程忙等待。通过 B 选项的分析中发现上述伪代码并不满足“让权等待”的同步准则，C 错误。若 while(TSL(&amp;lock)) 在关中断状态下执行，当 TSL(&amp;lock) 一直为 true 时，不再开中断，则系统可能会因此终止，D 错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：同步问题设计</span>
</div>
<div class="exam-stem"><p>有 A、B 两人通过信箱进行辩论，每个人都从自己的信箱中取得对方的问题，将答案和向对方提出的新问题组成一个邮件放人对方的信箱中。假设 A 的信箱最多放 M 个邮件，B 的信箱最多放 N 个邮件。初始时 A 的信箱中有 x 个邮件 ( 0&lt;x&lt;M )，B 的的信箱中有 y 个邮件 ( 0&lt;y&lt;N )。辩论者每取出一个邮件，邮件数减 1。A 和 B 两人的操作过程描述如下：</p>
<p><code>`</code></p>
<p>A {</p>
<p>    while (true) {</p>
<p>        从 A 的信箱中取出一个邮件；</p>
<p>        回答问题并提出一个新问题；</p>
<p>        将新邮件放入 B 的信箱；</p>
<p>    }</p>
<p>}</p>
<p><code>`</code></p>
<p><code>`</code></p>
<p>B {</p>
<p>    while (true) {</p>
<p>        从 B 的信箱中取出一个邮件；</p>
<p>        回答问题并提出一个新问题；</p>
<p>        将新邮件放入 A 的信箱；</p>
<p>    }</p>
<p>}</p>
<p><code>`</code></p>
<p>当信箱不为空时，辩论者才能从信箱中取邮件，否则等待。当信箱不满时，辩论者才能将新邮件放入信箱，否则等待。请添加必要的信号量和 P、V（或 wait、signal）操作，以实现上述过程的同步。要求写出完整的过程，并说明信号量的含义和初值。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p><code>`</code></p>
<p>semaphore A_full = x;        // A 信箱中已有的邮件个数</p>
<p>semaphore A_empty = M - x;   // A 信箱还可以放多少个邮件</p>
<p>semaphore B_full = y;        // B 信箱中已有的邮件个数</p>
<p>semaphore B_empty = N - y;   // B 信箱中还能放多少个邮件</p>
<p>semaphore A_mutex = 1;       // 互斥访问 A 信箱</p>
<p>semaphore B_mutex = 1;       // 互斥访问 B 信箱</p>
<p>A() {</p>
<p>  while (1) {</p>
<p>    P(A_full);</p>
<p>    P(A_mutex);</p>
<p>    从A信箱中取出一个邮件;</p>
<p>    V(A_mutex);</p>
<p>    V(A_empty);</p>
<p>    回答问题并提出新问题;</p>
<p>    P(B_empty);</p>
<p>    P(B_mutex);</p>
<p>    将信件放入B邮箱;</p>
<p>    V(B_mutex);</p>
<p>    V(B_full);</p>
<p>  }</p>
<p>}</p>
<p>B() {</p>
<p>  while (1) {</p>
<p>    P(B_full);</p>
<p>    P(B_mutex);</p>
<p>    从B信箱中取出一个邮件;</p>
<p>    V(B_mutex);</p>
<p>    V(B_empty);</p>
<p>    回答问题并提出新问题;</p>
<p>    P(A_empty);</p>
<p>    P(A_mutex);</p>
<p>    将信件放入A邮箱;</p>
<p>    V(A_mutex);</p>
<p>    V(A_full);</p>
<p>  }</p>
<p>}</p>
<p><code>`</code></p>
<p>【评分说明】 1）每对信号量的定义及初值正确，给分。</p>
<p>2）每个互斥信号量的 P、V 操作使用正确，各给分。</p>
<p>3）每个同步信号量的 P、V 操作使用正确，各给分。</p>
<p>4）其他答案酌情给分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 47 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：同步问题设计</span>
</div>
<div class="exam-stem"><p>系统中有多个生产者进程和多个消费者进程，共享一个能存放 1000 件产品的环形缓冲区（初始为空）。当缓冲区未满时，生产者进程可以放入其生产的一件产品，否则等待；当缓冲区未空时，消费者进程可以从缓冲区取走一件产品，否则等待。要求一个消费者进程从缓冲区连续取出 10 件产品后，其他消费者进程才可以取产品。请使用信号量 P、V（wait()，signal()）操作实现进程间的互斥与同步，要求写出完整的过程，并说明所用信号量的含义和初值。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>这是典型的生产者和消费者问题，只对典型问题加了一个条件，只需在标准模型上新加一 个信号量，即可完成指定要求。</p>
<p>设置四个变量 consumer_mutex、buffer_mutex、empty 和 full, consumer_mutex 用于一个控制一个消费者进程一个 周期（10 次）内对于缓冲区的控制，初值为 1；buffer_mutex 用于进程单次互斥的访问缓冲区，初值 为 1；empty 代表缓冲区的空位数，初值为 0；full 代表缓冲区的产品数，初值为 1000，具体进 程的描述如下：</p>
<p><code>`</code></p>
<p>semaphore consumer_mutex = 1;</p>
<p>semaphore buffer_mutex = 1;</p>
<p>semaphore full = 0;</p>
<p>semaphore empty = 1000;</p>
<p>Consumer() {</p>
<p>  while (1) {</p>
<p>    P(consumer_mutex);</p>
<p>    for (int i = 0; i &lt; 10; i++) {</p>
<p>      P(full);</p>
<p>      P(buffer_mutex);</p>
<p>      从缓冲区取出产品;</p>
<p>      V(buffer_mutex);</p>
<p>      V(empty);</p>
<p>      消费产品;</p>
<p>    }</p>
<p>    V(consumer_mutex);</p>
<p>  }</p>
<p>}</p>
<p>Producer() {</p>
<p>  while (1) {</p>
<p>    P(empty);</p>
<p>    生产产品;</p>
<p>    P(buffer_mutex);</p>
<p>    将产品放入缓冲区;</p>
<p>    V(buffer_mutex);</p>
<p>    V(full);</p>
<p>  }</p>
<p>}</p>
<p><code>`</code></p>
<p>【评分说明】</p>
<p>①信号量的初值和含义都正确给 2 分。</p>
<p>②生产者之间的互斥操作正确给 1 分；生产者与消费者之间的同步操作正确给 2 分；消费者之间互斥操作正确给 1 分。</p>
<p>③控制消费者连续取产品数量正确给 2 分。</p>
<p>④仅给出经典生产者 - 消费者问题的信号量定义和伪代码描述最多给 3 分。</p>
<p>⑤若考生将题意理解成缓冲区至少有 10 件产品，消费者才能开始取，其他均正确，得 6 分。</p>
<p>⑥部分完全正确，酌情给分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：死锁产生的必要条件</span>
</div>
<div class="exam-stem"><p>某系统有 n 台互斥使用的同类设备，三个并发进程分别需要 3、4、5 台设备，可确保系统不发生死锁的设备数 n 最小为（ ）。</p>
<p>A. 9</p>
<p>B. 10</p>
<p>C. 11</p>
<p>D. 12</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 死锁产生的必要条件，三个并发进程分别需要 3、4、5 台设备，当系统只有 (3-1) + (4-1) + (5-1) =9 台设备时，第一个进程分配 2 台，第二个进程分配 3 台，第三个进程分配 4 台。这种情况下，三个进程均无法继续执行下去，发生死锁。当系统中再增加 1 台设备，也就是总共 10 台设备时，这最后 1 台设备分配给任意一个进程都可以顺利执行完成，因此保证系统不发生死锁的最小设备数为 10。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：同步问题设计</span>
</div>
<div class="exam-stem"><p>某博物馆最多可以容纳 500 人同时参观，有一个出入口，该出入口一次仅允许一个人通过。参观者的活动描述如下：</p>
<p><code>`</code></p>
<p>cobegin</p>
<p>参观者进程 i:</p>
<p>{</p>
<p>    ...</p>
<p>    进门；</p>
<p>    ...</p>
<p>    参观；</p>
<p>    ...</p>
<p>    出门；</p>
<p>    ...</p>
<p>}</p>
<p>coend</p>
<p><code>`</code></p>
<p>请添加必要的信号量和 P、V（或 wait()、signal()）操作，以实现上述过程中的互斥与同步。要求写出完整的过程，说明信号量的含义并赋初值。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>出入口一次仅允许一个人通过，设置互斥信号量 mutex, 初值为 1。博物馆最多可同时容 纳 500 人，故设置信号量 empty, 初值为 500。</p>
<p><code>`</code></p>
<p>semaphore empty = 500;</p>
<p>semaphore mutex = 1;</p>
<p>visitor() {</p>
<p>    P(empty);</p>
<p>    P(mutex);</p>
<p>    进门;</p>
<p>    V(mutex);</p>
<p>    参观;</p>
<p>    P(mutex);</p>
<p>    出门;</p>
<p>    V(mutex);</p>
<p>    V(empty);</p>
<p>}</p>
<p><code>`</code></p>
<p>【评分说明】</p>
<p>①信号量初值给 1 分，说明含义给 1 分，两个信号量的初值和含义共 4 分。</p>
<p>②对 mutex 的 P、V 操作正确给 2 分。</p>
<p>③对 empty 的 P、V 操作正确给 1 分。</p>
<p>④其他答案，参照①~③的标准给分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：进程同步与互斥-信号量（生产者-消费者变型）</span>
</div>
<div class="exam-stem"><p>某银行提供 1 个服务窗口和 10 个顾客等待座位。顾客到达银行时，若有空座位，则到取号机领取一个号，等待叫号。取号机每次仅允许一位顾客使用。当营业员空闲时，通过叫号选取一位顾客，并为其服务。顾客和营业员的活动过程描述如下：</p>
<p><code>`</code>c</p>
<p>cobegin</p>
<p>{</p>
<p>    process 顾客 i</p>
<p>    {</p>
<p>        从取号机获得一个号码;</p>
<p>        等待叫号;</p>
<p>        获得服务;</p>
<p>    }</p>
<p>    process 营业员</p>
<p>    {</p>
<p>        while (TRUE) {</p>
<p>            叫号;</p>
<p>            为顾客服务;</p>
<p>        }</p>
<p>    }</p>
<p>}coend</p>
<p><code>`</code></p>
<p>请添加必要的信号量和 P、V（或 <code>wait()</code>、<code>signal()</code>）操作实现上述过程的互斥和同步。要求写出完整的过程，说明信号量的含义并赋初值。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>定义信号量：</p>
<p>- <code>seets = 10</code>：空座位数（资源信号量）</p>
<p>- <code>mutex = 1</code>：取号机互斥信号量</p>
<p>- <code>haveCustom = 0</code>：顾客与营业员同步，无顾客时营业员休息</p>
<p><code>`</code>c</p>
<p>semaphore seets = 10;      // 有 10 个座位的资源信号量</p>
<p>semaphore mutex = 1;       // 取号机互斥信号量</p>
<p>semaphore haveCustom = 0;  // 顾客与营业员同步，无顾客时营业员休息</p>
<p>process 顾客 {</p>
<p>    P(seets);                 // 等空位</p>
<p>    P(mutex);                 // 申请使用取号机</p>
<p>    从取号机上取号;</p>
<p>    V(mutex);                 // 取号完毕</p>
<p>    V(haveCustom);            // 通知营业员有新顾客到来</p>
<p>    等待营业员叫号;</p>
<p>    V(seets);                 // 离开座位接受服务</p>
<p>}</p>
<p>process 营业员 {</p>
<p>    while (TRUE) {</p>
<p>        P(haveCustom);        // 没有顾客则休息</p>
<p>        叫号;</p>
<p>        为顾客服务;</p>
<p>    }</p>
<p>}</p>
<p><code>`</code></p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程同步与互斥-并发执行结果分析</span>
</div>
<div class="exam-stem"><p>有两个并发执行的进程 P1 和 P2，共享初值为 1 的变量 x。P1 对 x 加 1，P2 对 x 减 1。加 1 和减 1 操作的指令序列分别如下所示。</p>
<p><code>`</code>c</p>
<p>P1 // 加 1 操作</p>
<p>load R1, x // 取 x 到寄存器 R1 中</p>
<p>inc R1</p>
<p>store x, R1 // 将 R1 的内容存入 x</p>
<p>P2 // 减 1 操作</p>
<p>load R2, x // 取 x 到寄存器 R2 中</p>
<p>dec R2</p>
<p>store x, R2 // 将 R2 的内容存入 x</p>
<p><code>`</code></p>
<p>两个操作完成后，x 的值（）。</p>
<p>A. 可能为 -1 或 3</p>
<p>B. 只能为 1</p>
<p>C. 可能为 0、1 或 2</p>
<p>D. 可能为 -1、0、1 或 2</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>将 P1 中 3 条语句依次编号为 1,2,3；P2 中 3 条语句依次编号为 4,5,6。依次执行 1,2,3,4,5,6 得结果 1，依次执行 1,2,4,5,6,3 得结果 2，执行 4,5,1,2,3,6 得结果 0。因此结果 -1 不可能得出。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程同步与互斥-Peterson 算法</span>
</div>
<div class="exam-stem"><p>进程 P0 和 P1（补全）的共享变量定义及其初值为：</p>
<p><code>`</code>c</p>
<p>boolean flag[2];</p>
<p>int turn = 0;</p>
<p>flag[0] = FALSE;</p>
<p>flag[1] = FALSE;</p>
<p><code>`</code></p>
<p>若进程 P0 和 P1（补全）访问临界资源的类 C 伪代码实现如下：</p>
<p>进程 P0：</p>
<p><code>`</code>c</p>
<p>void P0() {</p>
<p>    while (TRUE) {</p>
<p>        flag[0] = TRUE;</p>
<p>        turn = 1;</p>
<p>        while (flag[1] &amp;&amp; (turn == 1));</p>
<p>        临界区；</p>
<p>        flag[0] = FALSE;</p>
<p>    }</p>
<p>}</p>
<p><code>`</code></p>
<p>进程 P1：</p>
<p><code>`</code>c</p>
<p>void P1() {</p>
<p>    while (TRUE) {</p>
<p>        flag[1] = TRUE;</p>
<p>        turn = 0;</p>
<p>        while (flag[0] &amp;&amp; (turn == 0));</p>
<p>        临界区；</p>
<p>        flag[1] = FALSE;</p>
<p>    }</p>
<p>}</p>
<p><code>`</code></p>
<p>则并发执行进程 P0 和 P1（补全）时产生的情形是（）。</p>
<p>A. 不能保证进程互斥进入临界区，会出现"饥饿"现象</p>
<p>B. 不能保证进程互斥进入临界区，不会出现"饥饿"现象</p>
<p>C. 能保证进程互斥进入临界区，会出现"饥饿"现象</p>
<p>D. 能保证进程互斥进入临界区，不会出现"饥饿"现象</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>这是 Peterson 算法 的实际实现，保证进入临界区的进程合理安全。该算法为了防止两个进程为进入临界区而无限期等待，设置变量 u，表示不允许进入临界区的编号，每个进程在先设置自己标志后再设置 u 标志，不允许另一个进程进入，这时，再同时检测另一个进程状态标志和不允许进入表示，这样可以保证当两个进程同时要求进入临界区时只允许一个进程进入临界区。保存的是较晚的一次赋值，因此较晚的进程等待，较早的进程进入。先到先入，后到等待，从而完成临界区访问的要求。</p>
<p>其实这里可以想象为两个人进门，每个人进门前都会和对方客套一句"你先走"。如果进门时没别人，就当和空气说句废话，然后大步登门入室；如果两人同时进门，就互相请先，但各自只客套一次，所以先客套的人请完对方，就等着对方请自己，然后光明正大地进门。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：信号量-资源可用数与等待进程数</span>
</div>
<div class="exam-stem"><p>设与某资源关联的信号量初值为 3，当前值为 1。若 M 表示该资源的可用个数，N 表示等待该资源的进程数，则 M、N 分别是（）。</p>
<p>A. 0、1</p>
<p>B. 1、0</p>
<p>C. 1、2</p>
<p>D. 2、0</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>信号量表示相关资源的当前可用数量。当信号量 K&gt;0 时，表示还有 K 个相关资源可用，所以该资源的可用个数是 1。而当信号量 K&lt;0 时，表示有 |K| 个进程在等待该资源。由于资源有剩余，可见没有其他进程等待使用该资源，故进程数为 0。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：进程同步与互斥-信号量、生产者-消费者</span>
</div>
<div class="exam-stem"><p>三个进程 P1、P2、P3（补全）互斥使用一个包含 N（N&gt;0）（补全）个单元的缓冲区。P1（补全）每次用 <code>produce()</code> 生成一个正整数并用 <code>put()</code> 送入缓冲区某一空单元中；P2（补全）每次用 <code>getodd()</code> 从该缓冲区中取出一个奇数并用 <code>countodd()</code> 统计奇数个数；P3（补全）每次用 <code>geteven()</code> 从该缓冲区中取出一个偶数并用 <code>counteven()</code> 统计偶数个数。请用信号量机制实现这三个进程的同步与互斥活动，并说明所定义信号量的含义。要求用伪代码描述。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>定义信号量：<code>odd = 0</code>（控制 P1 与 P2 之间奇数的同步）、<code>even = 0</code>（控制 P1 与 P3 之间偶数的同步）、<code>empty = N</code>（空缓冲区数量）、<code>mutex = 1</code>（互斥使用缓冲区）。</p>
<p><code>`</code></p>
<p>semaphore odd = 0, even = 0, empty = N, mutex = 1;</p>
<p>P1() {</p>
<p>    while (1) {</p>
<p>        x = produce();          // 生成一个数</p>
<p>        P(empty);               // 判断缓冲区是否有空单元</p>
<p>        P(mutex);               // 申请缓冲区使用权</p>
<p>        put(x);</p>
<p>        V(mutex);               // 释放缓冲区</p>
<p>        if (x % 2 == 0)</p>
<p>            V(even);            // 偶数，通知 P3</p>
<p>        else</p>
<p>            V(odd);             // 奇数，通知 P2</p>
<p>    }</p>
<p>}</p>
<p>P2() {</p>
<p>    while (1) {</p>
<p>        P(odd);                 // 等待奇数</p>
<p>        P(mutex);</p>
<p>        x = getodd();</p>
<p>        V(mutex);</p>
<p>        V(empty);               // 多出一个空单元</p>
<p>        countodd();</p>
<p>    }</p>
<p>}</p>
<p>P3() {</p>
<p>    while (1) {</p>
<p>        P(even);                // 等待偶数</p>
<p>        P(mutex);</p>
<p>        x = geteven();</p>
<p>        V(mutex);</p>
<p>        V(empty);</p>
<p>        counteven();</p>
<p>    }</p>
<p>}</p>
<p><code>`</code></p></div></div></details>
</div>
</div>"""

BODIES["ch2-4"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 11 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：银行家算法</span>
</div>
<div class="exam-stem"><p>某系统中有 A、B 两类资源各 6 个，t 时刻资源分配及需求情况如下表所示。</p>
<div class="table-wrap"><table><thead><tr>
<th>进程</th><th>A 已分配数量</th><th>B 已分配数量</th><th>A 需求总量</th><th>B 需求总量</th>
</tr></thead><tbody>
<tr><td>P1</td><td>2</td><td>3</td><td>4</td><td>4</td></tr>
<tr><td>P2</td><td>2</td><td>1</td><td>3</td><td>1</td></tr>
<tr><td>P3</td><td>1</td><td>2</td><td>3</td><td>4</td></tr>
</tbody></table></div>
<p>t 时刻安全性检测结果是（ ）。</p>
<p>A. 存在安全序列 P1、P2、P3</p>
<p>B. 存在安全序列 P2、P1、P3</p>
<p>C. 存在安全序列 P2、P3、P1</p>
<p>D. 不存在安全序列</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>首先求出 需求矩阵：</p>
<p>由 Allocation 得知当前 Available 为 (1,0)。由需求矩阵可知，初始只能满足 P2 的需求，选 项 A 错误。P2 释放资源后 Available 变为 (3,1)，此时仅能满足 P1 的需求，选 项 C 错误。 P1 释放资源后 Available 变为 (5,4)，可以满足 P 3 的需求，得到的安全序列为 P2, Pl, P3, 选项 B 正确，选项 D 错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 43 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：同步问题设计</span>
</div>
<div class="exam-stem"><p>有 n（n ≥ 3）位哲学家围坐在一张圆桌边，每位哲学家交替地就餐和思考。在圆桌中心有 m（m ≥ 1）个碗，每两位哲学家之间有一根筷子。每位哲学家必须取到一个碗和两侧的筷子后，才能就餐，进餐完毕，将碗和筷子放回原位，并继续思考。为使尽可能多的哲学家同时就餐，且防止出现死锁现象，请使用信号量的 P、V 操作（wait()、signal() 操作）描述上述过程中的互斥与同步，并说明所用信号量及初值的含义。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>回顾传统的哲学家就餐问题，假设餐桌上有 n 个哲学家、根筷子，那么可以用这种方法避免死锁：限制至多允许 n-1 个哲学家同时“抢”筷子，那么至少会有 1 个哲学家可以获得两根筷子并顺利进餐，于是不可能发生死锁的情况。</p>
<p>本题可以用碗这个限制资源来避免死锁：当碗的数量 m 小于哲学家的数量 n 时，可以直接让碗的资源量等于 m，确保不会出现所有哲学家都拿一侧筷子而无限等待另一侧筷子进而造成死锁的情况；当碗的数量大于等于哲学家的数量时，为了让碗起到同样的限制效果，我们让碗的资源量等于 -1，这样就能保证最多只有 n-1 个哲学家同时进餐，所以得到碗的资源量为 min{n-1, m}。在进 PV 操作时，碗的资源量起限制哲学家取筷子的作用，所以需要先对碗的资源量进行 P 操作。具体过程如下：</p>
<p><code>`</code></p>
<p>// 限制哲学家能同时拿到盘子的数量</p>
<p>semaphore fork[n] = {1};</p>
<p>// 并发盘子数量 &lt; n</p>
<p>semaphore plate = min(m, n-1);</p>
<p>philosopher(int i) {</p>
<p>while (1) {</p>
<p>think();</p>
<p>P(plate);</p>
<p>P(fork[i]);</p>
<p>P(fork[(i + 1) % n]);</p>
<p>eat();</p>
<p>V(fork[i]);</p>
<p>V(fork[(i + 1) % n]);</p>
<p>V(plate);</p>
<p>}</p>
<p>}</p>
<p><code>`</code></p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：死锁产生的必要条件</span>
</div>
<div class="exam-stem"><p>下列关于死锁的叙述中，正确的是（ ）。</p>
<p>Ⅰ、可以通过剥夺进程资源解除死锁</p>
<p>Ⅱ、死锁的预防方法能确保系统不发生死锁</p>
<p>Ⅲ、银行家算法可以判断系统是否处于死锁状态</p>
<p>Ⅳ、当系统出现死锁时，必然有两个或两个以上的进程处于阻塞态</p>
<p>A. 仅Ⅱ、Ⅲ</p>
<p>B. 仅Ⅰ、Ⅱ、Ⅳ</p>
<p>C. 仅Ⅰ、Ⅱ、Ⅲ</p>
<p>D. 仅Ⅰ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 死锁 相关知识。剥夺进程资源，将其分配给其他死锁进程，可以解除死锁，Ⅰ正确。死锁预防是死锁处理策略（死锁预防、死锁避免、死锁检测）中最为严苛的一种策略，破坏死锁产生的 4 个必要条件之一。可以确保系统不发生死锁，Ⅱ正确。银行家算法是一种死锁避免算法，用于计算动态资源分配的完全性以避免系统进入死锁状态，不能用于判断系统是否处于死锁，Ⅲ错误。通过简化资源分配图可以检测系统是否为死锁状态，当系统出现死锁时，资源分配图不可完全简化。只有两个成两个以上的进程才会出现“环”而不能被简化，Ⅳ正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：银行家算法</span>
</div>
<div class="exam-stem"><p>假设系统中有 4 个同类资源，进程 P1、P2 和 P3 需要的资源数分别为 4、3 和 1，P1、P2 和 P3 已申请到的资源数分别为 2、1 和 0，则执行安全性检测算法的结果是（）。</p>
<p>A. 不存在安全序列，系统处于不安全状态</p>
<p>B. 存在多个安全序列，系统处于安全状态</p>
<p>C. 存在唯一安全序列 P3、P1、P2，系统处于安全状态</p>
<p>D. 存在唯一安全序列 P3、P2、P1，系统处于安全状态</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察安全性检查，由题中数据可知，仅剩最后一个同类资源，若将其分给 P1 或 P2，则均无法正常执行；若分给 P3，则 P3 正常执行完成后，释放的这个资源仍无法使 P1、P2 正常执行，故不存在安全序列，选 A。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：死锁预防、临界资源</span>
</div>
<div class="exam-stem"><p>系统中有 3 个不同的临界资源 R1 、 R2 和 R3 ，被 4 个进程 p1 、 p2 、 p3 及 p4 共享。各进程对资源的需求为： p1 申请 R1 和 R2 ， p2 申请 R2 和 R3 ， p3 申请 R1 和 R3 ， p4 申请 R2 。若系统出现死锁，则处于死锁状态的进程数至少是（ ）。</p>
<p>A. 1</p>
<p>B. 2</p>
<p>C. 3</p>
<p>D. 4</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>对于本题，先满足一个进程的资源需求，再看其他进程是否能出现死锁状态。因为 p4 只申请一个资源，当将 R2 分配给 p4 后， p4 执行完后将 R2 释放，这时使得系统满足死锁的条件是 R1 分配给 p1 ， R2 分配给 p2 ， R3 分配给 p3 （或者 R2 分配给 p1 ， R3 分配给 p2 ， R1 分配给 p3 ）。穷举其他情况如 p1 申请的资源 R1 和 R2 ，先都分配给 p1 ，运行完并释放占有的资源后，可以分别将 R1 、 R2 和 R3 分配给 p3 、 p4 和 p2 ，也满足系统死锁的条件。各种情况需要使得处于死锁状态的进程数至少为 3。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：死锁的处理方法</span>
</div>
<div class="exam-stem"><p>若系统 S1 采用死锁避免方法，S2 采用死锁检测方法。下列叙述中，正确的是（）。</p>
<p>Ⅰ、S1 会限制用户申请资源的顺序，而 S2 不会</p>
<p>Ⅱ、S1 需要进程运行所需的资源总量信息，而 S2 不需要</p>
<p>Ⅲ、S1 不会给可能导致死锁的进程分配资源，而 S2 会</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅱ、Ⅲ</p>
<p>C. 仅Ⅰ、Ⅲ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>死锁处理 采用三种策略：死锁预防、死锁避免、死锁检测和解除。</p>
<p>死锁预防，采用破坏产生死锁的四个必要条件中的一个或几个，以防止发生死锁。其中之一的“破坏循环等待条件”，一般采用顺序资源分配法，首先给系统的资源编号，规定每个进程必须按编号递增的顺序请求资源，也就是限制了用户申请资源的顺序，故 I 的前半句属于死锁预防的范畴。</p>
<p>银行家算法是最著名的死锁避免算法，其中的最大需求矩阵 MAX 定义了每一个进程对 m 类资源的最大需求量，系统在执行安全性算法中都会检查此次资源试分配后，系统是否处于安全状态，若不安全则将本次的试探分配作废。</p>
<p>在死锁的检测和解除中，在系统为进程分配资源时不采取任何措施，但提供死锁的检测和解除的手段。故 II、III 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：死锁产生的必要条件</span>
</div>
<div class="exam-stem"><p>某系统有 n 台互斥使用的同类设备，三个并发进程分别需要 3、4、5 台设备，可确保系统不发生死锁的设备数 n 最小为（ ）。</p>
<p>A. 9</p>
<p>B. 10</p>
<p>C. 11</p>
<p>D. 12</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 死锁产生的必要条件，三个并发进程分别需要 3、4、5 台设备，当系统只有 (3-1) + (4-1) + (5-1) =9 台设备时，第一个进程分配 2 台，第二个进程分配 3 台，第三个进程分配 4 台。这种情况下，三个进程均无法继续执行下去，发生死锁。当系统中再增加 1 台设备，也就是总共 10 台设备时，这最后 1 台设备分配给任意一个进程都可以顺利执行完成，因此保证系统不发生死锁的最小设备数为 10。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：银行家算法</span>
</div>
<div class="exam-stem"><p>下列关于银行家算法的叙述中，正确的是（ ）。</p>
<p>A. 银行家算法可以预防死锁</p>
<p>B. 当系统处于安全状态时，系统中一定无死锁进程</p>
<p>C. 当系统处于不安全状态时，系统中一定会出现死锁进程</p>
<p>D. 银行家算法破坏了死锁必要条件中的“请求和保持”条件</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>银行家算法 是避免死锁的方法，破坏死锁产生的必要条件是预防死锁的方法。利用银行家算法，系统处于安全状态时就可以避免死锁（即此时必然无死锁）；当系统进入不安全状态后便可能进入死锁状态（但也不是必然）。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：死锁-银行家算法、安全序列</span>
</div>
<div class="exam-stem"><p>假设 5 个进程 P0、P1、P2、P3、P4（补全）共享三类资源 R1、R2、R3（补全），这些资源总数分别为 18、6、22。T0 时刻的资源分配情况如下表所示（补全），此时存在的一个安全序列是（）。</p>
<div class="table-wrap"><table><thead><tr>
<th>进程</th><th>已分配资源 R1</th><th>已分配资源 R2</th><th>已分配资源 R3</th><th>资源最大需求 R1</th><th>资源最大需求 R2</th><th>资源最大需求 R3</th>
</tr></thead><tbody>
<tr><td>P0</td><td>3</td><td>2</td><td>3</td><td>5</td><td>5</td><td>10</td></tr>
<tr><td>P1</td><td>4</td><td>0</td><td>3</td><td>5</td><td>3</td><td>6</td></tr>
<tr><td>P2</td><td>4</td><td>0</td><td>5</td><td>4</td><td>0</td><td>11</td></tr>
<tr><td>P3</td><td>2</td><td>0</td><td>4</td><td>4</td><td>2</td><td>5</td></tr>
<tr><td>P4</td><td>3</td><td>1</td><td>4</td><td>4</td><td>2</td><td>4</td></tr>
</tbody></table></div>
<p>A. P0, P2, P4, P1, P3（补全）</p>
<p>B. P1, P0, P3, P4, P2（补全）</p>
<p>C. P2, P1, P0, P3, P4（补全）</p>
<p>D. P3, P4, P2, P1, P0（补全）</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>首先求得各进程的需求矩阵 Need 与可利用资源矢量 Available：</p>
<p>资源已分配总数为 (16,3,19)，故 Available = (18,6,22) - (16,3,19) = (2,3,3)。</p>
<p>- 初始时 Available=(2,3,3) 只能满足 P2、P3、P4，排除 A、C。</p>
<p>- 尝试给 P1 分配资源，P1 完成后 Available 将变为 (6,3,6)，无法满足 P0 的需求，排除 B。</p>
<p>- 尝试给 P3 分配资源，P3 完成后 Available 将变为 (4,3,7)，该向量能满足其他所有进程的需求。</p>
<p>所以，以 P3 开头的所有序列都是安全序列，D 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：死锁-银行家算法、安全序列</span>
</div>
<div class="exam-stem"><p>某时刻进程的资源使用情况如下表所示（补全）：</p>
<div class="table-wrap"><table><thead><tr>
<th>进程</th><th>已分配资源 R1</th><th>已分配资源 R2</th><th>已分配资源 R3</th><th>尚需分配 R1</th><th>尚需分配 R2</th><th>尚需分配 R3</th><th>可用资源 R1</th><th>可用资源 R2</th><th>可用资源 R3</th>
</tr></thead><tbody>
<tr><td>P1</td><td>2</td><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td><td>0</td><td>2</td><td>1</td></tr>
<tr><td>P2</td><td>1</td><td>2</td><td>0</td><td>1</td><td>3</td><td>2</td><td></td><td></td><td></td></tr>
<tr><td>P3</td><td>0</td><td>1</td><td>1</td><td>1</td><td>3</td><td>1</td><td></td><td></td><td></td></tr>
<tr><td>P4</td><td>0</td><td>0</td><td>1</td><td>2</td><td>0</td><td>0</td><td></td><td></td><td></td></tr>
</tbody></table></div>
<p>此时的安全序列是（）。</p>
<p>A. P1, P2, P3, P4（补全）</p>
<p>B. P1, P4, P3, P2（补全）</p>
<p>C. P1, P3, P2, P4（补全）</p>
<p>D. 不存在</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题应采用排除法，逐个代入分析。当剩余资源分配给 P1，待 P1 执行完后，可用资源数为 (2,2,1)，此时仅能满足 P4 的需求，排除 A、B；接着分配给 P4，待 P4 执行完后，可用资源数为 (2,2,2)，此时已无法满足任何进程的需求，排除 C。此外，本题还可以使用银行家算法求解（对于选择题来说，显得过于复杂）。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：死锁-资源分配与死锁条件（鸽巢原理）</span>
</div>
<div class="exam-stem"><p>某计算机系统中有 8 台打印机，由 K 个进程竞争使用，每个进程最多需要 3 台打印机。该系统可能会发生死锁的 K 的最小值是（）。</p>
<p>A. 2</p>
<p>B. 3</p>
<p>C. 4</p>
<p>D. 5</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>这种题用到组合数学中鸽巢原理的思想。考虑最极端情况，因为每个进程最多需要 3 台打印机，如果每个进程已经占有了 2 台打印机，那么只要还有多的打印机，总能满足一个进程达到 3 台的条件，然后顺利执行，所以将 8 台打印机分给 K 个进程，每个进程有 2 台打印机，这个情况就是极端情况，K 为 4。</p></div></div></details>
</div>
</div>"""

BODIES["ch3-1"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 25 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：虚拟页式管理、地址翻译</span>
</div>
<div class="exam-stem"><p>某 32 位系统采用基于二级页表的请求分页存储管理方式，按字节编址，页目录项和页表项长度均为 4 字节，虚拟地址结构如下所示。</p>
<p>页目录号（10 位）  页号（10 位）  页内偏移量（12 位）</p>
<p>某 C 程序中数组 a[1024][1024]的起始虚拟地址为 1080 0000H，数组元素占 4 字节，该程序运行时，其进程的页目录起始物理地址为 0020 1000H，请回答下列问题。</p>
<p>(1) 数组元素 a[1][2]的虚拟地址是什么？对应的页目录号和页号分别是什么？对应的页目录项的物理地址是什么？若该目录项中存放的页框号为 00301H，则 a[1][2]所在页对应的页表项的物理地址是什么？</p>
<p>(2) 数组 a 在虚拟地址空间中所占区域是否必须连续？在物理地址空间中所占区域是否必须连续？</p>
<p>(3) 已知数组 a 按行优先方式存放，若对数组 a 分别按行遍历和按列遍历，则哪一种遍历方式的局部性更好？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1） ①页面大小= 2^12 B = 4096B = 4KB。每个数组元素 4B，每个页面可以存放 4KB/4B= 1024 个数组元素，正好是数组的一行，数组 a 按行优先方式存放。10800000H 的虚 页号为 10800H，因此 a[0] 行存放在虚页号为 10800H 的页面中，a[1] 行存放在页号 为 10801H 的页面中。a[1][2] 的虚拟地址为 10801000H+4×2=10801008H。</p>
<p>②转换为二进制 0001 0000 1000 0000 0001 0000 0000 1000，根据虚拟地址结构可知，对 应的页目录号为 042H，页号为 001H。</p>
<p>③进程的页目录表起始地址为 00201000H，每个页目录项长 4B，因此 042H 号页目录 项的物理地址是 00201000H+4×42H=00201108H。</p>
<p>④页目录项存放的页框号为 00301H，二级页表的起始地址为 00301000H，因此 a[1][2] 所在页的页号为 001H，每个页表项 4B，因此对应的页表项物理地址是 00301000H + 001H×4 = 00301004H。</p>
<p>2）根据数组的随机存取特点，数组 a 在虚拟地址空间中所占的区域必须连续，由于数组 a 不止占用一页，相邻逻辑页在物理上不一定相邻，因此数组 a 在物理地址空间中所占的 区域可以不连续。</p>
<p>3）由 1）可知每个页面正好可以存放一整行的数组元素，“按行优先方式存放”意味着数 组的同一行的所有元素都存放在同一个页面中，同一列的各个元素都存放在不同的页面 中，因此数组 a 按行遍历的局部性较好。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：访存过程</span>
</div>
<div class="exam-stem"><p>下列因素中，影响请求分页系统有效（平均）访存时间的是（ ）。</p>
<p>Ⅰ. 缺页率</p>
<p>Ⅱ. 磁盘读写时间</p>
<p>Ⅲ. 内存访问时间</p>
<p>Ⅳ. 执行缺页处理程序的 CPU 时间</p>
<p>A. 仅Ⅱ、Ⅲ</p>
<p>B. 仅Ⅰ、Ⅳ</p>
<p>C. 仅Ⅰ、Ⅲ、Ⅳ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ和Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>I 影响缺页中断的频率，缺页率越高，平均访存时间越长；Ⅱ 和 Ⅳ 影响缺页中断的处理时 间，中断处理时间越长，平均访存时间越长；皿影响访问页表和访问目标物理地址的时间， 故Ⅰ、Ⅱ、Ⅲ 和Ⅳ 均正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件物理结构</span>
</div>
<div class="exam-stem"><p>下列选项中，支持文件长度可变、随机访问的磁盘存储空间分配方式是（ ）。</p>
<p>A. 索引分配</p>
<p>B. 链接分配</p>
<p>C. 连续分配</p>
<p>D. 动态分区分配</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>索引分配 支持变长的文件，同时可以随机访问文件的指定数据块，选项 A 正确。链接分配 不支持随机访问，需要依靠指针依次访问，选项 B 错误。连续分配的文件长度固定，不支持 可变文件长度（连续分配的文件长度虽然也可变，但是需大量移动数据，代价较大，相比之 下不太合适），选项 C 错误。动态分区分配是内存管理方式，不是磁盘空间的管理方式，选 项 D 错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：动态分区分配</span>
</div>
<div class="exam-stem"><p>在下列动态分区分配算法中，最容易产生内存碎片的是（ ）。</p>
<p>A. 首次适应算法</p>
<p>B. 最坏适应算法</p>
<p>C. 最佳适应算法</p>
<p>D. 循环首次适应算法</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>最佳适应算法总是匹配与当前大小要求最接近的空闲分区，但是大多数情况下空闲分区的大小不可能完全和当前要求的大小相等，几乎每次分配内存都会产生很小的难以利用的内存块，所以最佳适应算法最容易产生最多的内存碎片，选项 C 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：地址翻译、页表</span>
</div>
<div class="exam-stem"><p>某计算机主存按字节编址，采用二级分页存储管理，地址结构如下所示：</p>
<p>虚拟地址 20501225H 对应的页目录号、页号分别是（ ）。</p>
<p>A. 081H、101H</p>
<p>B. 081H、401H</p>
<p>C. 201H、101H</p>
<p>D. 201H、401H</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>题中给出的是十六进制地址，首先将它转化为二进制地址，然后用二进制地址去匹配题中对应的地址结构。转换为进制地址和地址结构的对应关系如下所示。</p>
<p>2050 1225H = 0010 0000 01010000 00010010 00100101</p>
<p>前 10 位、1120 位、2132 位分别对应页目录号、页号和页内偏移。把页目录号、页号单独拿出，转换为十六进制时缺少的位数在高位补零，0000 1000 0001、0001 0000 0001 分别对应 081H、101H，选项 A 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：段式内存管理</span>
</div>
<div class="exam-stem"><p>在分段存储管理系统中，用共享段表描述所有共享的段。若进程 P1 和 P2 共享段 S，下列叙述中，错误的是（ ）。</p>
<p>A. 在物理内存中仅保存一份段 S 的内容</p>
<p>B. 段 S 在 P1 和 P2 中应该具有相同的段号</p>
<p>C. P1 和 P2 共享段 S 在共享段表中的段表项</p>
<p>D. P1 和 P2 都不再使用段 S 时才回收段 S 所占的内存空间</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 段式管理。段的共享是通过两个作业的段表中相应表项指向被共享的段的同一个物理副本来实现的，因此在内存中仅保存一份段 s 的内容。选项 A 正确。段 S 对于进程 P1，P2 来说，使用位置可能不同，所以在不同进程中的逻辑段号可能不同，选项 B 错误。段表项存放的是段的物理地址，对于共享段 S 来说物理地址唯一，选项 C 正确。为了保证进程可以顺利使用段 S，段 S 必须确保在没有任何进程使用它后才能被删除，选项 D 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：外存空间管理</span>
</div>
<div class="exam-stem"><p>下列选项中，可用于文件系统管理空闲磁盘块的数据结构是（ ）。</p>
<p>Ⅰ. 位图</p>
<p>Ⅱ. 索引结点</p>
<p>Ⅲ. 空闲磁盘块链</p>
<p>Ⅳ. 文件分配表 (FAT)</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅰ、Ⅲ、Ⅳ</p>
<p>C. 仅Ⅰ、Ⅲ</p>
<p>D. 仅Ⅱ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>传统的文件系统 管理空间磁盘的方法 包括空闲表法、空闲链表法、位示图和成组链接法，Ⅰ、Ⅲ 正确。文件分配表（FAT）的表项与物理磁盘块一一对应，并且可以用一个特殊的数字 -1 表示文件的最后一块，用 -2 表示这个磁盘块是空闲的（当然，规定用 -3、-4 来表示也是可行的）。因此文件分配表（FAT）不仅记录了文件中各个块的先后链接关系，同时还标记了空闲的磁盘块，操作系统可以通过 FAT 对文件存储空间进行管理，Ⅳ正确。索引结点是操作系统为了实现文件名与文件信息分开而设计的数据结构，存储了文件描述信息，索引结点属于文件目录管理部分的内容，Ⅱ错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：地址翻译、clock算法</span>
</div>
<div class="exam-stem"><p>请根据题 44 图给出的虚拟存储管理方式，回答下列问题。</p>
<p>(1) 某虚拟地址对应的页目录号为 6，在相应的页表中对应的页号为 6，页内偏移量为 8，该虚拟地址的十六进制表示是什么？</p>
<p>(2) 寄存器 PDBR 用于保存当前进程的页目录起始地址，该地址是物理地址还是虚拟地址？进程切换时，PDBR 的内容是否会变化？说明理由。同一进程的线程切换时，PDBR 的内容是否会变化？说明理由。</p>
<p>(3) 为了支持改进型 CLOCK 置换算法，需要在页表项中设置哪些字段？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）由图可知，地址总长度为 32 位，高 20 位为虚页号，低 12 位为页内地址，且虚页号高 10 位为页目录号，低 10 位为页号。十六进制表示为 01806008H。</p>
<p>2）PDBR 为页目录基址地址寄存器（Page-Directory Base Register），其存储页目录表物理内存基地址。进程切换时，PDBR 的内容会变化；同一进程的线程切换时，PDBR 的内容不会变化。每个进程的地址空间、页目录和 PDBR 的内容存在一一对应的关系。进程切换时，地址空间发生了变化，对应的页目录及其起始地址也相应变化，因此需要用进程切换后当前进程的页目录起始地址刷新 PDBR。同一进程中的线程共享该进程的地址空间，其线程发生切换时，地址空间不变，线程使用的页目录不变，因此 PDBR 的内容也不变。</p>
<p>3）改进型 Clock 置换算法需要用到使用位和修改位，故需要设置访问字段（使用位）和修改字段（脏位）。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页表、地址翻译、中断IO</span>
</div>
<div class="exam-stem"><p>假定题 44 给出的计算机 M 采用二级分页虚拟存储管理方式，虚拟地址格式如下：</p>
<p>| 页目录号（10 位） | 页表索引（10 位） | 页内偏移量（12 位） |</p>
<p>请针对题 43 的函数 f1 和题 44 中的机器指令代码，回答下列问题。</p>
<p>(1) 函数 f1 的机器指令代码占多少页？</p>
<p>(2) 取第 1 条指令（push ebp）时，若在进行地址变换的过程中需要访问内存中的页目录和页表，则会分别访问它们各自的第几个表项（编号从 0 开始）？</p>
<p>(3) M 的 I/O 采用中断控制方式。若进程 P 在调用 f1 之前通过 scanf() 获取 n 的值，则在执行 scanf() 的过程中，进程 P 的状态会如何变化？CPU 是否会进入内核态？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）函数 1 的代码段中所有指令的虚拟地址的高 20 位相同，因此 1 的机器指令代码在同 一页中，仅占用 1 页。（1 分）页目录号用于寻找页目录的表项，该表项包含页表的位置。页表 索引用于寻找页表的表项，该表项包含页的位置。</p>
<p>2）push ebp 指令的虚拟地址的最高 10 位（页目录号）为 0000000001，中间 10 位（页 表索引）为 0000000001，所以，取该指令时访问了页目录的第 1 个表项，（1 分）在对应的页 表中访问了第 1 个表项。（1 分）</p>
<p>3）在执行 scanf0 的过程中，进程 P 因等待输入而从执行态变为阻塞态。（1 分）输入结束 时，P 被中断处理程序唤醒，变为就绪态。（1 分）P 被调度程序调度，变为运行态。（1 分）CPU 状态会从用户态变为内核态。（1 分）</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：动态分区分配</span>
</div>
<div class="exam-stem"><p>某计算机按字节编址，其动态分区内存管理采用最佳适应算法，每次分配和回收内存后都对空闲分区链重新排序。当前空闲分区信息如下表所示。</p>
<div class="table-wrap"><table><thead><tr>
<th>分区起始地址</th><th>20K</th><th>500K</th><th>1000K</th><th>200K</th>
</tr></thead><tbody>
<tr><td>分区大小</td><td>40KB</td><td>80KB</td><td>100KB</td><td>200KB</td></tr>
</tbody></table></div>
<p>回收起始地址为 60K、大小为 140KB 的分区后，系统中空闲分区的数量、空闲分区链第一个分区的起始地址和大小分别是（ ）。</p>
<p>A. 3、20K、380KB</p>
<p>B. 3、500K、80KB</p>
<p>C. 4、20K、180KB</p>
<p>D. 4、500K、80KB</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>参考 动态内存内存回收过程，回收起始地址为 60K、大小为 140KB 的分区时，它与表中第一个分区和第四个分区合并，成为起始地址为 20K、大小为 380KB 的分区，剩余 3 个空闲分区。在回收内存后，算法会对空闲分区链按分区大小由小到大进行排序，表中的第二个分区排第一。所以选择 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：地址翻译、段式内存管理</span>
</div>
<div class="exam-stem"><p>某进程的段表内容如下所示。</p>
<p>[图表] 段长 内存起始地址 权限 状态 100 6000 只读 在内存 200 · · · 读写 不在内存 300 4000 读写 在内存 段号 0 1 2</p>
<p>当访问段号为 2、段内地址为 400 的逻辑地址时，进行地址转换的结果是（ ）。</p>
<p>A. 段缺失异常</p>
<p>B. 得到内存地址 4400</p>
<p>C. 越权异常</p>
<p>D. 越界异常</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>分段系统的逻辑地址 A 到物理地址 E 之间的地址变换过程参考 该节。</p>
<p>题目中段号为 2 的段长为 300，小于段内地址为 400，故发生越界异常，D 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：页面置换算法、clock算法</span>
</div>
<div class="exam-stem"><p>某系统采用改进型 CLOCK 置换算法，页表项中字段 A 为访问位，M 为修改位。A=0 表示页最近没有被访问，A=1 表示页最近被访问过。M=0 表示页没有被修改过，M=1 表示页被修改过。按 (A, M) 所有可能的取值，将页分为四类：(0, 0)、(1, 0)、(0, 1) 和 (1, 1)，则该算法淘汰页的次序为（ ）。</p>
<p>A. (0, 0), (0, 1), (1,0), (1, 1)</p>
<p>B. (0, 0), (1, 0), (0, 1), (1, 1)</p>
<p>C. (0, 0), (0, 1), (1, 1), (1, 0)</p>
<p>D. (0, 0), (1, 1), (0, 1), (1, 0)</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>改进型 Clock 也称为 “二次机会（Second-Chance）算法的增强版”，依据页的访问位 A 和修改位 M 将页分成四类：</p>
<p>- (0, 0)：最近未被访问，未被修改 —— 优先淘汰</p>
<p>- (0, 1)：最近未被访问，但被修改 —— 淘汰代价较大（需写回磁盘），次优先</p>
<p>- (1, 0)：最近被访问，未被修改 —— 说明该页仍有用，再次保留</p>
<p>- (1, 1)：最近被访问，已被修改 —— 最不愿意淘汰</p>
<p>因此，淘汰顺序是按照代价和“是否有用”排序的：</p>
<p>👉 (0, 0) &lt; (0, 1) &lt; (1, 0) &lt; (1, 1)</p>
<p>✅ 正确答案是：A. (0, 0), (0, 1), (1, 0), (1, 1)</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页表、虚拟页式管理</span>
</div>
<div class="exam-stem"><p>某计算机系统按字节编址，采用二级页表的分页存储管理方式，虚拟地址格式如下所示：</p>
<p>页目录号（10 位）页表索引（10 位）页内偏移量（12 位）</p>
<p>请回答下列问题。</p>
<p>(1) 页和页框的大小各为多少字节？进程的虚拟地址空间大小为多少页？</p>
<p>(2) 假定页目录项和页表项均占 4 个字节，则进程的页目录和页表共占多少页？要求写出计算过程。</p>
<p>(3) 若某指令周期内访问的虚拟地址为 0100 0000H 和 0111 2048H，则进行地址转换时共访问多少个二级页表？要求说明坪由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）在分页存储管理方式 中，将用户程序的地址空间分为若干固定大小的区域，称为“页”或“页面”。相应地，将内存空间分为若干物理块或页框（frame），页和页框大小相同。因此，页和页框大小均为 212 B = 4 KB。进程的虚拟地址空间大小为 232/212=220 页。</p>
<p>2） (210×4)/212 （页目录所占页数）+ (220×4)/212 （页表所占页数）= 1025 页。</p>
<p>3）需要访问一个二级页表。因为虚拟地址 01000000H 和 01112048H 的最高 10 位的值都是 4，页目录号相同，访问的是同一个二级页表。</p>
<p>【评分说明】用其他方法计算，思路和结果正确同样给分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：位图法</span>
</div>
<div class="exam-stem"><p>文件系统用 位图法 表示磁盘空间的分配情况，位图存于磁盘的 32～127 号块中，每个盘块占 1024 个字节，盘块和块内字节均从 0 开始编号。假设要释放的盘块号为 409612，则位图中要修改的位所在的盘块号和块内字节序号分别是（ ）。</p>
<p>A. 81、1</p>
<p>B. 81、2</p>
<p>C. 82、1</p>
<p>D. 82、2</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>盘块号＝起始块号 + ⌊盘块号/(1024x8)」= 32 + ⌊409612/(1024x8)」= 32 + 50 = 82，这里问的是块内字节号而不是位号，因此还需要除以 8（1 字节=8 位），块内字节号= ⌊（盘块号%(1024x8))/8」= 1。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：页表</span>
</div>
<div class="exam-stem"><p>下列选项中，属于多级页表优点的是（ ）。</p>
<p>A. 加快地址变换速度</p>
<p>B. 减少缺页中断次数</p>
<p>C. 减少页表项所占字节数</p>
<p>D. 减少页表所占的连续内存空间</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>多级页表 不仅不会加快地址的变换速度，而且会因为增加更多的查表过程，使地址转换速度减慢；也不会减少缺页中断的次数，反而如果访问过程中多级的页表都不在内存中，会大大增加缺页的次数，也并不会减少页表项所占的字节数，而多级页表能够减少页表所占的连续内存空间，即当页表太大时，将页表再分级，可以把每张页表控制在一页之内，减少页表所占的连续内存空间，因此选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：地址翻译、TLB、页表</span>
</div>
<div class="exam-stem"><p>下列措施中，能加快虚实地址转换的是（ ）。</p>
<p>I. 增大快表 (TLB) 容量</p>
<p>II. 让页表常驻内存</p>
<p>III. 增大交换区 (swap)</p>
<p>A. 仅 I</p>
<p>B. 仅 II</p>
<p>C. 仅 I、II</p>
<p>D. 仅 II、IIII</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>虚实地址转换 是指逻辑地址和物理地址的转换。增大快表容量能把更多的表项装入快表中，会加快虚实地址转换的平均速率；让页表常驻内存可以省去一 些不在内存中的页表从磁盘上调入的过程，也能加快虚实地址转换；增大交换区对虚实地址转换速度无影响，因此 I、II 正确，选 C。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：外存空间管理、位图法</span>
</div>
<div class="exam-stem"><p>现有一个容量为 10GB 的磁盘分区，磁盘空间以簇 (Cluster) 为单位进行分配，簇的大小为 4KB，若采用位图法管理该分区的空闲空间，即用一位 (bit) 标识一个簇是否被分配，则存放该位图所需簇的个数为（ ）。</p>
<p>A. 80</p>
<p>B. 320</p>
<p>C. 80K</p>
<p>D. 320K</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>簇 的总数为 10GB/4KB = 2.5M, 用一位标识一簇是否被分配，则整个磁盘共需要 2.5M 位，即需要 2.5M/8 =320KB, 因此共需要 320KB/4KB = 80 个簇，选 A。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页表、虚拟页式管理</span>
</div>
<div class="exam-stem"><p>某计算机主存按字节编址，逻辑地址和物理地址都是 32 位，页表项大小为 4 字节。请回答下列问题。</p>
<p>(1) 若使用一级页表的分页存储管理方式，逻辑地址结构为：</p>
<p>[图表] 页号（20 位） 页内偏移量（12 位）</p>
<p>则页的大小是多少字节？页表最大占用多少字节？</p>
<p>(2) 若使用二级页表的分页存储管理方式，逻辑地址结构为：</p>
<p>[图表] 页目录号（10 位） 页表索引（10 位） 页内偏移量（12 位）</p>
<p>设逻辑地址为 LA，请分别给出其对应的页目录号和页表索引的表达式。</p>
<p>(3) 采用 (1) 中的分页存储管理方式，一个代码段起始逻辑地址为 0000 8000H，其长度为 8KB，被装载到从物理地址 0090 0000H 开始的连续主存空间中。页表从主存 0020 0000H 开始的物理地址处连续存放，如下图所示（地址大小自下向上递增）。请计算出该代码段对应的两个页表项的物理地址、这两个页表项中的页框号以及代码页面 2 的起始物理地址。</p>
<p>[图表] 页框号 2 物理地址 2 页框号 1 物理地址 1 0020 0000H 页表 代码页面 1 代码页面 2 物理地址 3 0090 0000H</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）因为主存按字节编址，页内偏移量是 12 位，所以页大小为 212 B= 4 KB。（1 分）</p>
<p>页表项数为 220 ，故该一级页表最大为 220×4 B = 4 MB。（2 分）</p>
<p>2）页目录号可表示为：(((unsigned int)(LA)) &gt;&gt; 22) &amp; 0x3FF。（1 分）</p>
<p>页表索引可表示为：(((unsigned int)(LA)) &gt;&gt; 12) &amp; 0x3FF。（1 分）</p>
<p>【评分说明】</p>
<p>①页目录号也可以写成 (unsigned int)(LA) &gt; 22；如果两个表达式没有对 LA 进行类型转换，同样给分。</p>
<p>②如果用除法和其他开销很大的运算方法，但对基本原理是理解的，同样给分。</p>
<p>③参考答案给出的是 C 语言的描述，用其他语言（包括自然语言）正确地表述了，同样给分。</p>
<p>3）代码页面 1 的逻辑地址为 00008000H，表明其位于第 8 个页的位置，对应页表中的第 8 个页表项，所以第 8 个页表项的物理地址 = 页表起始地址 + 8×页表项的字节数 = 00200000H + 8×4 = 00200020H。由此可得如下图所示的答案。（3 分）</p>
<p>[图表] 00901H 00900H 0020 0024H 0020 0020H 代码页面2 代码页面1 0090 1000H 0090 0000H 页表</p>
<p>【评分说明】共 5 个答数。物理地址 1 和物理地址 2 共 1 分；页框号 1 和页框号 2 共 1 分；物理地址 3 给 1 分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：内存管理-地址变换、链接阶段</span>
</div>
<div class="exam-stem"><p>在虚拟内存管理中，地址变换机构将逻辑地址变换为物理地址，形成该逻辑地址的阶段是（）。</p>
<p>A. 编辑</p>
<p>B. 编译</p>
<p>C. 链接</p>
<p>D. 装载</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>编译后的模块需要经过链接才能装载，而链接后形成的地址才是整个程序的完整逻辑地址空间。以 C 语言为例：C 语言经过预处理 (cpp)→编译 (ccl)→汇编 (as)→链接 (ld) 产生可执行文件。其中链接的前一步，产生了可重定位的二进制的目标文件。C 语言采用源文件独立编译的方法，如程序 main.c，file1.c, file2.c, file1.h, file2.h，在链接的前一步生成了 main.o, file1.o, file2.o，这些目标模块采用的逻辑地址都从 0 开始，但只是相对于该模块的逻辑地址。链接器将这三个文件，libc 和其他的库文件链接成一个可执行文件。链接阶段主要完成了重定位，形成整个程序的完整逻辑地址空间。</p>
<p>例如，file1.o 的逻辑地址为 01023，main.o 的逻辑地址为 01023，假设链接时将 file1.o 链接在 main.o 之后，则重定位之后 file1.o 对应的逻辑地址就应为 1024~2047。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：内存管理-缺页处理</span>
</div>
<div class="exam-stem"><p>在缺页处理过程中，操作系统执行的操作可能是（）。</p>
<p>I、修改页表</p>
<p>II、磁盘 I/O</p>
<p>III、分配页框</p>
<p>A. 仅 I、II</p>
<p>B. 仅 II</p>
<p>C. 仅 III</p>
<p>D. I、II 和 III</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>缺页中断产生后，需要在内存中找到空闲页框并分配给需要访问的页（可能涉及页面置换），之后缺页中断处理程序调用设备驱动程序做磁盘 I/O，将位于外存上的页面调入内存，调入后需要修改页表，将页表中代表该页是否在内存的标志位（或有效位）置为 1，并将物理页框号填入相应位置，若必要还需修改其他相关表项等。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页面置换-FIFO、CLOCK、地址翻译</span>
</div>
<div class="exam-stem"><p>设某计算机的逻辑地址空间和物理地址空间均为 64KB，按字节编址。若某进程最多需要 6 页（Page）数据存储空间，页的大小为 1KB，操作系统采用固定分配局部置换策略为此进程分配 4 个页框（Page Frame）。在时刻 260 前该进程访问情况见下表（访问位即使用位）（表格补全）：</p>
<div class="table-wrap"><table><thead><tr>
<th>页号</th><th>页框号</th><th>装入时刻</th><th>访问位</th>
</tr></thead><tbody>
<tr><td>0</td><td>7</td><td>130</td><td>1</td></tr>
<tr><td>1</td><td>4</td><td>230</td><td>1</td></tr>
<tr><td>2</td><td>2</td><td>200</td><td>1</td></tr>
<tr><td>3</td><td>9</td><td>160</td><td>1</td></tr>
</tbody></table></div>
<p>当该进程执行到时刻 260 时，要访问逻辑地址为 17CAH 的数据。请回答下列问题：</p>
<p>(1) 该逻辑地址对应的页号是多少？</p>
<p>(2) 若采用先进先出 (FIFO) 置换算法，该逻辑地址对应的物理地址？要求给出计算过程。</p>
<p>(3) 采用时钟 (CLOCK) 置换算法，该逻辑地址对应的物理地址是多少？要求给出计算过程（设搜索下一页的指针按顺时针方向移动，且指向当前 2 号页框，示意图如下：CLOCK 指针环绕 4 个页框，顺时针顺序为 2→4→7→9→2，初始指向 2 号页框）。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 17CAH = (0001 0111 1100 1010)₂。页面大小为 1KB = 2^10 B，页内偏移占 10 位，故高 6 位为页号，页号 = 5。</p>
<p>(2) FIFO：装入时刻最早的页是 0 号页（时刻 130），淘汰 0 号页，将 5 号页装入页框 7。物理地址 = (0001 1111 1100 1010)₂ = 1FCAH。</p>
<p>(3) CLOCK：初始指针指向 2 号页框，4 个页框的访问位均为 1。查找顺序为 2→4→7→9，各页框访问位依次清零；第 5 次查找指针回到 2 号页框，其访问位已为 0，故淘汰 2 号页，将 5 号页装入页框 2。物理地址 = (0000 1011 1100 1010)₂ = 0BCAH。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：内存管理-二级页表与页目录表</span>
</div>
<div class="exam-stem"><p>某计算机采用二级页表的分页存储管理方式，按字节编址，页大小为 2^10 B（补全），页表项大小为 2B，逻辑地址结构为 <code>| 页目录号 | 页号 | 页内偏移量 |</code>。逻辑地址空间大小为 2^16 页（补全），则表示整个逻辑地址空间的页目录表中包含表项的个数至少是（）。</p>
<p>A. 64</p>
<p>B. 128</p>
<p>C. 256</p>
<p>D. 512</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>页大小为 2^10 B，页表项大小为 2B，故一页可以存放 2^9 个页表项；逻辑地址空间大小为 2^16 页，即共需 2^16 个页表项，则需要 2^7 个页面保存页表项，即页目录表中包含表项的个数至少是 128（补全）。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：内存管理-动态分区最佳适配</span>
</div>
<div class="exam-stem"><p>某基于动态分区存储管理的计算机，其主存容量为 55MB（初始为空闲），采用最佳适配 (Best Fit) 算法，分配和释放的顺序为：分配 15MB、分配 30MB、释放 15MB、分配 8MB、分配 6MB（补全），此时主存中最大空闲分区的大小是（）。</p>
<p>A. 7MB</p>
<p>B. 9MB</p>
<p>C. 10MB</p>
<p>D. 15MB</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>最佳适应算法是指每次为作业分配内存空间时，总是找到能满足空间大小需要的最小的空闲分区给作业，可以产生最小的内存空闲分区，如下图所示。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：请求分页-TLB、缺页中断、LRU 置换、地址转换</span>
</div>
<div class="exam-stem"><p>请求分页管理系统中，假设某进程的页表内容如下表所示（补全）：</p>
<div class="table-wrap"><table><thead><tr>
<th>页号</th><th>页框（Page Frame）号</th><th>有效位（存在位）</th>
</tr></thead><tbody>
<tr><td>0</td><td>101H</td><td>1</td></tr>
<tr><td>1</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>254H</td><td>1</td></tr>
</tbody></table></div>
<p>页面大小为 4KB，一次内存的访问时间是 100ns，一次快表（TLB）的访问时间是 10ns，处理一次缺页的平均时间 10^8 ns（已含更新 TLB 和页表的时间），进程的驻留集大小固定为 2，采用最近最少使用置换算法 (LRU) 和局部淘汰策略。假设</p>
<p>① TLB 初始为空；</p>
<p>② 地址转换时先访问 TLB，若 TLB 未命中，再访问页表（忽略访问页表之后的 TLB 更新时间）；</p>
<p>③ 有效位为 0 表示页面不在内存，产生缺页中断，缺页中断处理后，返回到产生缺页中断的指令处重新执行。</p>
<p>设有虚地址访问序列 2362H、1565H、25A5H，请问：</p>
<p>(1) 依次访问上述三个虚地址，各需多少时间？给出计算过程。</p>
<p>(2) 基于上述访问序列，虚地址 1565H 的物理地址是多少？请说明理由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 页面大小为 4KB，即 2^12，页内地址占虚地址低 12 位，页号占高 4 位。</p>
<p>- 2362H：页号 P=2。访问快表 10ns（初始为空，未命中）→ 访问页表 100ns 得到页框号 254H → 合成物理地址 254362H 后访问主存 100ns，共 10ns+100ns+100ns = 210ns。</p>
<p>- 1565H：页号 P=1。访问快表 10ns 未命中 → 访问页表 100ns，有效位为 0，页面不在内存 → 缺页中断处理 10^8 ns → 重新访问快表 10ns 命中 → 合成物理地址后访问主存 100ns，共 10ns+100ns+10^8ns+10ns+100ns = 100 000 220ns。</p>
<p>- 25A5H：页号 P=2。访问快表 10ns，因之前访问过 2362H，快表中已有 2 号页表项，命中 → 合成物理地址 2545A5H → 访问主存 100ns，共 10ns+100ns = 110ns。</p>
<p>(2) 该进程驻留集大小为 2，访问 2362H 后驻留集中已有 0 号页与 2 号页。访问 1565H 需调入 1 号页，采用 LRU 算法且最近访问的是 2 号页，故淘汰 0 号页，将 1 号页装入页框 101H。合成的物理地址为 101565H。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：内存管理-分段存储（最大段长）</span>
</div>
<div class="exam-stem"><p>一个分段存储管理系统中，地址长度为 32 位，其中段号占 8 位，则最大段长是（）。</p>
<p>A. 2^8 字节（补全）</p>
<p>B. 2^16 字节（补全）</p>
<p>C. 2^24 字节（补全）</p>
<p>D. 2^32 字节（补全）</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>段式管理的逻辑地址分为段号和位移量两部分，段内位移的最大值就是最大段长。地址长度为 32 位，段号占 8 位，则位移量占 32-8=24 位，故最大段长为 2^24 B（补全）。</p></div></div></details>
</div>
</div>"""

BODIES["ch3-2"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 20 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：虚拟页式管理、地址翻译</span>
</div>
<div class="exam-stem"><p>某 32 位系统采用基于二级页表的请求分页存储管理方式，按字节编址，页目录项和页表项长度均为 4 字节，虚拟地址结构如下所示。</p>
<p>页目录号（10 位）  页号（10 位）  页内偏移量（12 位）</p>
<p>某 C 程序中数组 a[1024][1024]的起始虚拟地址为 1080 0000H，数组元素占 4 字节，该程序运行时，其进程的页目录起始物理地址为 0020 1000H，请回答下列问题。</p>
<p>(1) 数组元素 a[1][2]的虚拟地址是什么？对应的页目录号和页号分别是什么？对应的页目录项的物理地址是什么？若该目录项中存放的页框号为 00301H，则 a[1][2]所在页对应的页表项的物理地址是什么？</p>
<p>(2) 数组 a 在虚拟地址空间中所占区域是否必须连续？在物理地址空间中所占区域是否必须连续？</p>
<p>(3) 已知数组 a 按行优先方式存放，若对数组 a 分别按行遍历和按列遍历，则哪一种遍历方式的局部性更好？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1） ①页面大小= 2^12 B = 4096B = 4KB。每个数组元素 4B，每个页面可以存放 4KB/4B= 1024 个数组元素，正好是数组的一行，数组 a 按行优先方式存放。10800000H 的虚 页号为 10800H，因此 a[0] 行存放在虚页号为 10800H 的页面中，a[1] 行存放在页号 为 10801H 的页面中。a[1][2] 的虚拟地址为 10801000H+4×2=10801008H。</p>
<p>②转换为二进制 0001 0000 1000 0000 0001 0000 0000 1000，根据虚拟地址结构可知，对 应的页目录号为 042H，页号为 001H。</p>
<p>③进程的页目录表起始地址为 00201000H，每个页目录项长 4B，因此 042H 号页目录 项的物理地址是 00201000H+4×42H=00201108H。</p>
<p>④页目录项存放的页框号为 00301H，二级页表的起始地址为 00301000H，因此 a[1][2] 所在页的页号为 001H，每个页表项 4B，因此对应的页表项物理地址是 00301000H + 001H×4 = 00301004H。</p>
<p>2）根据数组的随机存取特点，数组 a 在虚拟地址空间中所占的区域必须连续，由于数组 a 不止占用一页，相邻逻辑页在物理上不一定相邻，因此数组 a 在物理地址空间中所占的 区域可以不连续。</p>
<p>3）由 1）可知每个页面正好可以存放一整行的数组元素，“按行优先方式存放”意味着数 组的同一行的所有元素都存放在同一个页面中，同一列的各个元素都存放在不同的页面 中，因此数组 a 按行遍历的局部性较好。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：访存过程</span>
</div>
<div class="exam-stem"><p>下列因素中，影响请求分页系统有效（平均）访存时间的是（ ）。</p>
<p>Ⅰ. 缺页率</p>
<p>Ⅱ. 磁盘读写时间</p>
<p>Ⅲ. 内存访问时间</p>
<p>Ⅳ. 执行缺页处理程序的 CPU 时间</p>
<p>A. 仅Ⅱ、Ⅲ</p>
<p>B. 仅Ⅰ、Ⅳ</p>
<p>C. 仅Ⅰ、Ⅲ、Ⅳ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ和Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>I 影响缺页中断的频率，缺页率越高，平均访存时间越长；Ⅱ 和 Ⅳ 影响缺页中断的处理时 间，中断处理时间越长，平均访存时间越长；皿影响访问页表和访问目标物理地址的时间， 故Ⅰ、Ⅱ、Ⅲ 和Ⅳ 均正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：页面置换算法、LRU</span>
</div>
<div class="exam-stem"><p>某系统采用 LRU 页置换算法和局部置换策略，若系统为进程 P 预分配了 4 个页框，进程 P 访问页号的序列为 0, 1, 2, 7, 0, 5, 3, 5, 0, 2, 7, 6，则进程访问上述页的过程中，产生页置换的总次数是（ ）。</p>
<p>A. 3</p>
<p>B. 4</p>
<p>C. 5</p>
<p>D. 6</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>LRU 每次执行页面置换时会换出最近最久没有使用过的页面。第一次访问 5 页面时，会把最久未被使用的 1 页面换出，第一次访问 3 页面时，会把最久未访问的 2 页面换出。具体的页面置换情况如下图所示：</p>
<div class="table-wrap"><table><thead><tr>
<th>访问页面</th><th>0</th><th>1</th><th>2</th><th>7</th><th>0</th><th>5</th><th>3</th><th>5</th><th>0</th><th>2</th><th>7</th><th>6</th>
</tr></thead><tbody>
<tr><td>物理块</td><td>1</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>物理块</td><td></td><td>1</td><td>1</td><td>1</td><td>1</td><td>5</td><td>5</td><td>5</td><td>5</td><td>5</td><td>5</td><td>6</td></tr>
<tr><td>物理块</td><td></td><td></td><td>2</td><td>2</td><td>2</td><td>2</td><td>3</td><td>3</td><td>3</td><td>3</td><td>7</td><td>7</td></tr>
<tr><td>物理块</td><td></td><td></td><td></td><td>7</td><td>7</td><td>7</td><td>7</td><td>7</td><td>7</td><td>2</td><td>2</td><td>2</td></tr>
<tr><td>缺页否</td><td>√</td><td>√</td><td>√</td><td>√</td><td></td><td>√</td><td>√</td><td></td><td></td><td>√</td><td>√</td><td>√</td></tr>
</tbody></table></div>
<p>需要注意的是：题中问的是页置换算法，而不是缺页次数，所以前 4 次缺页未还也的操作不考虑在内，答案为 5 次，故选 C。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：地址翻译、clock算法</span>
</div>
<div class="exam-stem"><p>请根据题 44 图给出的虚拟存储管理方式，回答下列问题。</p>
<p>(1) 某虚拟地址对应的页目录号为 6，在相应的页表中对应的页号为 6，页内偏移量为 8，该虚拟地址的十六进制表示是什么？</p>
<p>(2) 寄存器 PDBR 用于保存当前进程的页目录起始地址，该地址是物理地址还是虚拟地址？进程切换时，PDBR 的内容是否会变化？说明理由。同一进程的线程切换时，PDBR 的内容是否会变化？说明理由。</p>
<p>(3) 为了支持改进型 CLOCK 置换算法，需要在页表项中设置哪些字段？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）由图可知，地址总长度为 32 位，高 20 位为虚页号，低 12 位为页内地址，且虚页号高 10 位为页目录号，低 10 位为页号。十六进制表示为 01806008H。</p>
<p>2）PDBR 为页目录基址地址寄存器（Page-Directory Base Register），其存储页目录表物理内存基地址。进程切换时，PDBR 的内容会变化；同一进程的线程切换时，PDBR 的内容不会变化。每个进程的地址空间、页目录和 PDBR 的内容存在一一对应的关系。进程切换时，地址空间发生了变化，对应的页目录及其起始地址也相应变化，因此需要用进程切换后当前进程的页目录起始地址刷新 PDBR。同一进程中的线程共享该进程的地址空间，其线程发生切换时，地址空间不变，线程使用的页目录不变，因此 PDBR 的内容也不变。</p>
<p>3）改进型 Clock 置换算法需要用到使用位和修改位，故需要设置访问字段（使用位）和修改字段（脏位）。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：驻留集</span>
</div>
<div class="exam-stem"><p>某进程访问页面的序列如下所示。</p>
<p>[图表] · ··, 1, 3, 4, 5, 6, 0, 3, 2, 3, 2,     0, 4, 0, 3, 2, 9, 2, 1, · ·· 时间</p>
<p>若工作集的窗口大小为 6，则在 t 时刻的工作集为（ ）。</p>
<p>A. {6, 0, 3, 2}</p>
<p>B. {2, 3, 0, 4}</p>
<p>C. {0, 4, 3, 2, 9}</p>
<p>D. {4, 5, 6, 0, 3, 2}</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在任一时刻 t，都存在一个 集合，它包含所有最近 k 次（该题窗口大小为 6）内存访问所访问过的页面。这个集合 w(k, t) 就是工作集。该题中最近 6 次访问的页面分别为 6, 0, 3, 2, 3, 2, 再去除重复的页面，形成的工作集为 {6, 0, 3, 2}。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：页面置换算法、clock算法</span>
</div>
<div class="exam-stem"><p>某系统采用改进型 CLOCK 置换算法，页表项中字段 A 为访问位，M 为修改位。A=0 表示页最近没有被访问，A=1 表示页最近被访问过。M=0 表示页没有被修改过，M=1 表示页被修改过。按 (A, M) 所有可能的取值，将页分为四类：(0, 0)、(1, 0)、(0, 1) 和 (1, 1)，则该算法淘汰页的次序为（ ）。</p>
<p>A. (0, 0), (0, 1), (1,0), (1, 1)</p>
<p>B. (0, 0), (1, 0), (0, 1), (1, 1)</p>
<p>C. (0, 0), (0, 1), (1, 1), (1, 0)</p>
<p>D. (0, 0), (1, 1), (0, 1), (1, 0)</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>改进型 Clock 也称为 “二次机会（Second-Chance）算法的增强版”，依据页的访问位 A 和修改位 M 将页分成四类：</p>
<p>- (0, 0)：最近未被访问，未被修改 —— 优先淘汰</p>
<p>- (0, 1)：最近未被访问，但被修改 —— 淘汰代价较大（需写回磁盘），次优先</p>
<p>- (1, 0)：最近被访问，未被修改 —— 说明该页仍有用，再次保留</p>
<p>- (1, 1)：最近被访问，已被修改 —— 最不愿意淘汰</p>
<p>因此，淘汰顺序是按照代价和“是否有用”排序的：</p>
<p>👉 (0, 0) &lt; (0, 1) &lt; (1, 0) &lt; (1, 1)</p>
<p>✅ 正确答案是：A. (0, 0), (0, 1), (1, 0), (1, 1)</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页表、虚拟页式管理</span>
</div>
<div class="exam-stem"><p>某计算机系统按字节编址，采用二级页表的分页存储管理方式，虚拟地址格式如下所示：</p>
<p>页目录号（10 位）页表索引（10 位）页内偏移量（12 位）</p>
<p>请回答下列问题。</p>
<p>(1) 页和页框的大小各为多少字节？进程的虚拟地址空间大小为多少页？</p>
<p>(2) 假定页目录项和页表项均占 4 个字节，则进程的页目录和页表共占多少页？要求写出计算过程。</p>
<p>(3) 若某指令周期内访问的虚拟地址为 0100 0000H 和 0111 2048H，则进行地址转换时共访问多少个二级页表？要求说明坪由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）在分页存储管理方式 中，将用户程序的地址空间分为若干固定大小的区域，称为“页”或“页面”。相应地，将内存空间分为若干物理块或页框（frame），页和页框大小相同。因此，页和页框大小均为 212 B = 4 KB。进程的虚拟地址空间大小为 232/212=220 页。</p>
<p>2） (210×4)/212 （页目录所占页数）+ (220×4)/212 （页表所占页数）= 1025 页。</p>
<p>3）需要访问一个二级页表。因为虚拟地址 01000000H 和 01112048H 的最高 10 位的值都是 4，页目录号相同，访问的是同一个二级页表。</p>
<p>【评分说明】用其他方法计算，思路和结果正确同样给分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：页框分配和置换策略</span>
</div>
<div class="exam-stem"><p>在请求分页系统中，页面分配策略与页面置换策略不能组合使用的是（ ）。</p>
<p>A. 可变分配，全局置换</p>
<p>B. 可变分配，局部置换</p>
<p>C. 固定分配，全局置换</p>
<p>D. 固定分配，局部置换</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察内存置换策略：对各进程进行固定分配时页面数不变，不可能出现全局置换。而 A、B、D 是现代操作系统中常见的 3 种策略。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：页面置换算法、LRU</span>
</div>
<div class="exam-stem"><p>系统为某进程分配了 4 个页框，该进程已访问的页号序列为 2, 0, 2, 9, 3, 4, 2, 8, 2, 4, 8, 4, 5。若进程要访问的下一页的页号为 7，依据 LRU 算法，应淘汰页的页号是（ ）。</p>
<p>A. 2</p>
<p>B. 3</p>
<p>C. 4</p>
<p>D. 8</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>参考 LRU，对页号序列从后往前计数，直到数到 4（页框数）个不同的数字为止，这个停止的数字就是要淘汰的页号（最近最久未使用的页），题中为页号 2。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：页表</span>
</div>
<div class="exam-stem"><p>下列选项中，属于多级页表优点的是（ ）。</p>
<p>A. 加快地址变换速度</p>
<p>B. 减少缺页中断次数</p>
<p>C. 减少页表项所占字节数</p>
<p>D. 减少页表所占的连续内存空间</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>多级页表 不仅不会加快地址的变换速度，而且会因为增加更多的查表过程，使地址转换速度减慢；也不会减少缺页中断的次数，反而如果访问过程中多级的页表都不在内存中，会大大增加缺页的次数，也并不会减少页表项所占的字节数，而多级页表能够减少页表所占的连续内存空间，即当页表太大时，将页表再分级，可以把每张页表控制在一页之内，减少页表所占的连续内存空间，因此选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：Belady异常</span>
</div>
<div class="exam-stem"><p>在页式虚拟存储管理系统中，采用某些页面置换算法，会出现 Belady 异常现象，即进程的缺页次数会随着分配给该进程的页框个数的增加而增加。下列算法中，可能出现 Belady 异常现象的是（ ）。</p>
<p>I. LRU 算法</p>
<p>II. FIFO 算法</p>
<p>III. OPT 算法</p>
<p>A. 仅 II</p>
<p>B. 仅 I、II</p>
<p>C. 仅 I、III</p>
<p>D. 仅 II、III</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>只有 FIFO 算法才会导致 Belady 异常，选 A。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页表、虚拟页式管理</span>
</div>
<div class="exam-stem"><p>某计算机主存按字节编址，逻辑地址和物理地址都是 32 位，页表项大小为 4 字节。请回答下列问题。</p>
<p>(1) 若使用一级页表的分页存储管理方式，逻辑地址结构为：</p>
<p>[图表] 页号（20 位） 页内偏移量（12 位）</p>
<p>则页的大小是多少字节？页表最大占用多少字节？</p>
<p>(2) 若使用二级页表的分页存储管理方式，逻辑地址结构为：</p>
<p>[图表] 页目录号（10 位） 页表索引（10 位） 页内偏移量（12 位）</p>
<p>设逻辑地址为 LA，请分别给出其对应的页目录号和页表索引的表达式。</p>
<p>(3) 采用 (1) 中的分页存储管理方式，一个代码段起始逻辑地址为 0000 8000H，其长度为 8KB，被装载到从物理地址 0090 0000H 开始的连续主存空间中。页表从主存 0020 0000H 开始的物理地址处连续存放，如下图所示（地址大小自下向上递增）。请计算出该代码段对应的两个页表项的物理地址、这两个页表项中的页框号以及代码页面 2 的起始物理地址。</p>
<p>[图表] 页框号 2 物理地址 2 页框号 1 物理地址 1 0020 0000H 页表 代码页面 1 代码页面 2 物理地址 3 0090 0000H</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）因为主存按字节编址，页内偏移量是 12 位，所以页大小为 212 B= 4 KB。（1 分）</p>
<p>页表项数为 220 ，故该一级页表最大为 220×4 B = 4 MB。（2 分）</p>
<p>2）页目录号可表示为：(((unsigned int)(LA)) &gt;&gt; 22) &amp; 0x3FF。（1 分）</p>
<p>页表索引可表示为：(((unsigned int)(LA)) &gt;&gt; 12) &amp; 0x3FF。（1 分）</p>
<p>【评分说明】</p>
<p>①页目录号也可以写成 (unsigned int)(LA) &gt; 22；如果两个表达式没有对 LA 进行类型转换，同样给分。</p>
<p>②如果用除法和其他开销很大的运算方法，但对基本原理是理解的，同样给分。</p>
<p>③参考答案给出的是 C 语言的描述，用其他语言（包括自然语言）正确地表述了，同样给分。</p>
<p>3）代码页面 1 的逻辑地址为 00008000H，表明其位于第 8 个页的位置，对应页表中的第 8 个页表项，所以第 8 个页表项的物理地址 = 页表起始地址 + 8×页表项的字节数 = 00200000H + 8×4 = 00200020H。由此可得如下图所示的答案。（3 分）</p>
<p>[图表] 00901H 00900H 0020 0024H 0020 0020H 代码页面2 代码页面1 0090 1000H 0090 0000H 页表</p>
<p>【评分说明】共 5 个答数。物理地址 1 和物理地址 2 共 1 分；页框号 1 和页框号 2 共 1 分；物理地址 3 给 1 分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：缺页异常</span>
</div>
<div class="exam-stem"><p>若用户进程访问内存时产生缺页，则下列选项中，操作系统可能执行的操作是（ ）。</p>
<p>I. 处理越界错</p>
<p>II. 置换页</p>
<p>III. 分配内存</p>
<p>A. 仅 I、II</p>
<p>B. 仅 II、III</p>
<p>C. 仅 I、III</p>
<p>D. I、II 和 III</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>用户进程访问内存时缺页会发生缺页中断。发生 缺页中断，系统会执行的操作可能是置换页面或分配内存。系统内没有越界的错误，不会进行越界出错处理。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页面置换-驻留集扫描回收策略</span>
</div>
<div class="exam-stem"><p>某请求分页系统的局部页面置换策略如下：系统从 0 时刻开始扫描，每隔 5 个时间单位扫描一轮驻留集（扫描时间忽略不计），本轮没有被访问过的页框将被系统回收，并放入到空闲页框链尾，其中内容在下一次被分配之前不被清空。当发生缺页时，如果该页曾被使用过且还在空闲页框链表中，则重新放回进程的驻留集中；否则，从空闲页框链表头部取出一个页框。</p>
<p>假设不考虑其他进程的影响和系统开销，初始时进程驻留集为空。目前系统空闲页框链表中页框号依次为 32、15、21、41。进程 P 依次访问的 &lt;虚拟页号，访问时刻&gt; 是：</p>
<p>&lt;1, 1&gt;、&lt;3, 2&gt;、&lt;0, 4&gt;、&lt;0, 6&gt;、&lt;1, 11&gt;、&lt;0, 13&gt;、&lt;2, 14&gt;。请回答下列问题。</p>
<p>(1) 访问&lt;0, 4&gt;时，对应的页框号是什么？</p>
<p>(2) 访问&lt;1, 11&gt;时，对应的页框号是什么？说明理由。</p>
<p>(3) 访问&lt;2, 14&gt;时，对应的页框号是什么？说明理由。</p>
<p>(4) 该策略是否适合于时间局部性好的程序？说明理由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 21。访问 &lt;1,1&gt; 分配空闲链头页框 32，访问 &lt;3,2&gt; 分配页框 15，访问 &lt;0,4&gt; 分配页框 21。</p>
<p>(2) 32。时刻 5 扫描时 32、15、21 均被访问过，不回收；时刻 10 扫描时只有 21 在上一轮被访问，32、15 被回收并放入空闲链尾（空闲链变为 41→32→15），驻留集只剩 21。访问 &lt;1,11&gt; 时 1 号页曾被访问且页框 32 还在空闲链中（内容未清空），故将页框 32 重新放回驻留集。</p>
<p>(3) 41。访问 &lt;2,14&gt; 时发生缺页，2 号页不在空闲链中，从空闲链头部取出页框 41。</p>
<p>(4) 适合。该策略会保留最近访问过的页面，对时间局部性好的程序，刚被回收的页面更可能再次被访问，可从空闲页框链表中重新取回，减少缺页，优势更明显。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：用户态与内核态-"发生"与"执行"的区别</span>
</div>
<div class="exam-stem"><p>下列选项中，不可能在用户态发生的事件是（）。</p>
<p>A. 系统调用</p>
<p>B. 外部中断</p>
<p>C. 进程切换</p>
<p>D. 缺页</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题关键是对"在用户态发生"（与上题的"执行"区分）的理解。</p>
<p>对于 A，系统调用是操作系统提供给用户程序的接口，系统调用发生在用户态，被调用程序在核心态下执行。</p>
<p>对于 B，外部中断是用户态到核心态的"门"，也发生在用户态，在核心态完成中断过程。</p>
<p>对于 C，进程切换属于系统调用执行过程中的事件，只能发生在核心态。</p>
<p>对于 D，缺页产生后，在用户态发生缺页中断，然后进入核心态执行缺页中断服务程序。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：内存管理-抖动（thrashing）</span>
</div>
<div class="exam-stem"><p>当系统发生抖动 (thrashing) 时，可以采取的有效措施是（）。</p>
<p>I. 撤销部分进程</p>
<p>II. 增加磁盘交换区的容量</p>
<p>III. 提高用户进程的优先级</p>
<p>A. 仅 I</p>
<p>B. 仅 II</p>
<p>C. 仅 III</p>
<p>D. 仅 I、II</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在具有对换功能的操作系统中，通常把外存分为文件区和对换区。前者用于存放文件，后者用于存放从内存换出的进程。抖动现象是指刚刚被换出的页很快又要被访问，为此又要换出其他页，而该页又很快被访问，如此频繁地置换页面，以致大部分时间都花在页面置换上，引起系统性能下降。撤销部分进程可以减少所要用到的页面数，防止抖动。对换区大小和进程优先级都与抖动无关。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：内存管理-缺页处理</span>
</div>
<div class="exam-stem"><p>在缺页处理过程中，操作系统执行的操作可能是（）。</p>
<p>I、修改页表</p>
<p>II、磁盘 I/O</p>
<p>III、分配页框</p>
<p>A. 仅 I、II</p>
<p>B. 仅 II</p>
<p>C. 仅 III</p>
<p>D. I、II 和 III</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>缺页中断产生后，需要在内存中找到空闲页框并分配给需要访问的页（可能涉及页面置换），之后缺页中断处理程序调用设备驱动程序做磁盘 I/O，将位于外存上的页面调入内存，调入后需要修改页表，将页表中代表该页是否在内存的标志位（或有效位）置为 1，并将物理页框号填入相应位置，若必要还需修改其他相关表项等。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：用户态与内核态</span>
</div>
<div class="exam-stem"><p>下列选项中，在用户态执行的是（）。</p>
<p>A. 命令解释程序</p>
<p>B. 缺页处理程序</p>
<p>C. 进程调度程序</p>
<p>D. 时钟中断处理程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>缺页处理和时钟中断都属于中断，在内核态执行；进程调度是操作系统内核进程，无须用户干预，在核心态执行；命令解释程序属于命令接口，是四个选项中唯一能面对用户的，它在用户态执行。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页面置换-FIFO、CLOCK、地址翻译</span>
</div>
<div class="exam-stem"><p>设某计算机的逻辑地址空间和物理地址空间均为 64KB，按字节编址。若某进程最多需要 6 页（Page）数据存储空间，页的大小为 1KB，操作系统采用固定分配局部置换策略为此进程分配 4 个页框（Page Frame）。在时刻 260 前该进程访问情况见下表（访问位即使用位）（表格补全）：</p>
<div class="table-wrap"><table><thead><tr>
<th>页号</th><th>页框号</th><th>装入时刻</th><th>访问位</th>
</tr></thead><tbody>
<tr><td>0</td><td>7</td><td>130</td><td>1</td></tr>
<tr><td>1</td><td>4</td><td>230</td><td>1</td></tr>
<tr><td>2</td><td>2</td><td>200</td><td>1</td></tr>
<tr><td>3</td><td>9</td><td>160</td><td>1</td></tr>
</tbody></table></div>
<p>当该进程执行到时刻 260 时，要访问逻辑地址为 17CAH 的数据。请回答下列问题：</p>
<p>(1) 该逻辑地址对应的页号是多少？</p>
<p>(2) 若采用先进先出 (FIFO) 置换算法，该逻辑地址对应的物理地址？要求给出计算过程。</p>
<p>(3) 采用时钟 (CLOCK) 置换算法，该逻辑地址对应的物理地址是多少？要求给出计算过程（设搜索下一页的指针按顺时针方向移动，且指向当前 2 号页框，示意图如下：CLOCK 指针环绕 4 个页框，顺时针顺序为 2→4→7→9→2，初始指向 2 号页框）。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 17CAH = (0001 0111 1100 1010)₂。页面大小为 1KB = 2^10 B，页内偏移占 10 位，故高 6 位为页号，页号 = 5。</p>
<p>(2) FIFO：装入时刻最早的页是 0 号页（时刻 130），淘汰 0 号页，将 5 号页装入页框 7。物理地址 = (0001 1111 1100 1010)₂ = 1FCAH。</p>
<p>(3) CLOCK：初始指针指向 2 号页框，4 个页框的访问位均为 1。查找顺序为 2→4→7→9，各页框访问位依次清零；第 5 次查找指针回到 2 号页框，其访问位已为 0，故淘汰 2 号页，将 5 号页装入页框 2。物理地址 = (0000 1011 1100 1010)₂ = 0BCAH。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：请求分页-TLB、缺页中断、LRU 置换、地址转换</span>
</div>
<div class="exam-stem"><p>请求分页管理系统中，假设某进程的页表内容如下表所示（补全）：</p>
<div class="table-wrap"><table><thead><tr>
<th>页号</th><th>页框（Page Frame）号</th><th>有效位（存在位）</th>
</tr></thead><tbody>
<tr><td>0</td><td>101H</td><td>1</td></tr>
<tr><td>1</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>254H</td><td>1</td></tr>
</tbody></table></div>
<p>页面大小为 4KB，一次内存的访问时间是 100ns，一次快表（TLB）的访问时间是 10ns，处理一次缺页的平均时间 10^8 ns（已含更新 TLB 和页表的时间），进程的驻留集大小固定为 2，采用最近最少使用置换算法 (LRU) 和局部淘汰策略。假设</p>
<p>① TLB 初始为空；</p>
<p>② 地址转换时先访问 TLB，若 TLB 未命中，再访问页表（忽略访问页表之后的 TLB 更新时间）；</p>
<p>③ 有效位为 0 表示页面不在内存，产生缺页中断，缺页中断处理后，返回到产生缺页中断的指令处重新执行。</p>
<p>设有虚地址访问序列 2362H、1565H、25A5H，请问：</p>
<p>(1) 依次访问上述三个虚地址，各需多少时间？给出计算过程。</p>
<p>(2) 基于上述访问序列，虚地址 1565H 的物理地址是多少？请说明理由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 页面大小为 4KB，即 2^12，页内地址占虚地址低 12 位，页号占高 4 位。</p>
<p>- 2362H：页号 P=2。访问快表 10ns（初始为空，未命中）→ 访问页表 100ns 得到页框号 254H → 合成物理地址 254362H 后访问主存 100ns，共 10ns+100ns+100ns = 210ns。</p>
<p>- 1565H：页号 P=1。访问快表 10ns 未命中 → 访问页表 100ns，有效位为 0，页面不在内存 → 缺页中断处理 10^8 ns → 重新访问快表 10ns 命中 → 合成物理地址后访问主存 100ns，共 10ns+100ns+10^8ns+10ns+100ns = 100 000 220ns。</p>
<p>- 25A5H：页号 P=2。访问快表 10ns，因之前访问过 2362H，快表中已有 2 号页表项，命中 → 合成物理地址 2545A5H → 访问主存 100ns，共 10ns+100ns = 110ns。</p>
<p>(2) 该进程驻留集大小为 2，访问 2362H 后驻留集中已有 0 号页与 2 号页。访问 1565H 需调入 1 号页，采用 LRU 算法且最近访问的是 2 号页，故淘汰 0 号页，将 1 号页装入页框 101H。合成的物理地址为 101565H。</p></div></div></details>
</div>
</div>"""

BODIES["ch4-1"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 15 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：目录、inode</span>
</div>
<div class="exam-stem"><p>某文件系统的目录项由文件名和索引结点号构成。若每个目录项长度为 64 字节，其中 4 字节存放索引结点号，60 字节存放文件名。文件名由小写英文字母构成，则该文件系统能创建的文件数量的上限为（ ）。</p>
<p>A. 2^26</p>
<p>B. 2^32</p>
<p>C. 2^60</p>
<p>D. 2^64</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在总长为 64 字节的目录项中，索引结点占 4 字节，即 32 位。不同目录下的文件的文件名可以相同，所以在考虑系统创建最多文件数量时，只需考虑索引结点的个数，即创建文件数量上限 = 索引结点数量上限。整个系统中最多存储 2^32 个索引结点，因此整个系统最多可以表示 2^32 个文件，选项 B 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件物理结构</span>
</div>
<div class="exam-stem"><p>下列选项中，支持文件长度可变、随机访问的磁盘存储空间分配方式是（ ）。</p>
<p>A. 索引分配</p>
<p>B. 链接分配</p>
<p>C. 连续分配</p>
<p>D. 动态分区分配</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>索引分配 支持变长的文件，同时可以随机访问文件的指定数据块，选项 A 正确。链接分配 不支持随机访问，需要依靠指针依次访问，选项 B 错误。连续分配的文件长度固定，不支持 可变文件长度（连续分配的文件长度虽然也可变，但是需大量移动数据，代价较大，相比之 下不太合适），选项 C 错误。动态分区分配是内存管理方式，不是磁盘空间的管理方式，选 项 D 错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：外存空间管理</span>
</div>
<div class="exam-stem"><p>下列选项中，可用于文件系统管理空闲磁盘块的数据结构是（ ）。</p>
<p>Ⅰ. 位图</p>
<p>Ⅱ. 索引结点</p>
<p>Ⅲ. 空闲磁盘块链</p>
<p>Ⅳ. 文件分配表 (FAT)</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅰ、Ⅲ、Ⅳ</p>
<p>C. 仅Ⅰ、Ⅲ</p>
<p>D. 仅Ⅱ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>传统的文件系统 管理空间磁盘的方法 包括空闲表法、空闲链表法、位示图和成组链接法，Ⅰ、Ⅲ 正确。文件分配表（FAT）的表项与物理磁盘块一一对应，并且可以用一个特殊的数字 -1 表示文件的最后一块，用 -2 表示这个磁盘块是空闲的（当然，规定用 -3、-4 来表示也是可行的）。因此文件分配表（FAT）不仅记录了文件中各个块的先后链接关系，同时还标记了空闲的磁盘块，操作系统可以通过 FAT 对文件存储空间进行管理，Ⅳ正确。索引结点是操作系统为了实现文件名与文件信息分开而设计的数据结构，存储了文件描述信息，索引结点属于文件目录管理部分的内容，Ⅱ错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：文件系统、文件物理结构</span>
</div>
<div class="exam-stem"><p>某文件系统采用索引节点存放文件的属性和地址信息，簇大小为 4KB。每个文件索引节点占 64B，有 11 个地址项，其中直接地址项 8 个，一级、二级和三级间接地址项各 1 个，每个地址项长度为 4B。请回答下列问题。</p>
<p>(1) 该文件系统能支持的最大文件长度是多少？（给出计算表达式即可）</p>
<p>(2) 文件系统用 1M（1M= 2^20 ）个簇存放文件索引节点，用 512M 个簇存放文件数据。若一个图像文件的大小为 5600B，则该文件系统最多能存放多少个这样的图像文件？</p>
<p>(3) 若文件 F1 的大小为 6KB，文件 F2 的大小为 40KB，则该文件系统获取 F1 和 F2 最后一个簇的簇号需要的时间是否相同？为什么？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）簇大小为 4KB，每个地址项长度为 4B，故每簇有 4KB/4B = 1024 个地址项。最大文件的物理块数可达</p>
<p>8+1×1024+1×1024²+1×1024³</p>
<p>，每个物理块（簇）大小为 4KB，故最大文件长度为</p>
<p>(8+1×1024+1×1024²+1×1024³)×4KB=32KB+4MB+4GB+4TB</p>
<p>。</p>
<p>2）文件索引节点总个数为 1M×4KB/64B=64M，5600B 的文件占 2 个簇，512M 个簇可存放的文件总个数为 512M/2=256M。可表示的文件总个数受限于文件索引节点总个数，故能存储 64M 个大小为 5600B 的图像文件。</p>
<p>3）文件 F1 的大小为</p>
<p>6KB&lt;4KB×8=32KB</p>
<p>，故获取文件 F1 的最后一个簇的簇号只需要访问索引节点的直接地址项。文件 F2 的大小为 40KB，</p>
<p>4KB×8&lt;40KB&lt;4KB×8+4KB×1024</p>
<p>，故获取 F2 的最后一个簇的簇号还需要读一级索引表。综上，需要的时间不相同。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：inode、文件链接</span>
</div>
<div class="exam-stem"><p>若文件 f1 的硬链接为 f2，两个进程分别打开 f1 和 f2，获得对应的文件描述符为 fd1 和 fd2，则下列叙述中，正确的是（ ）。</p>
<p>Ⅰ. f1 和 f2 的读写指针位置保持相同</p>
<p>Ⅱ. f1 和 f2 共享同一个内存索引结点</p>
<p>Ⅲ. fd1 和 fd2 分别指向各自的用户打开文件表中的一项</p>
<p>A. 仅Ⅲ</p>
<p>B. 仅Ⅱ、Ⅲ</p>
<p>C. 仅Ⅰ、Ⅱ</p>
<p>D. Ⅰ、Ⅱ和Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>背景知识：</p>
<p>硬链接：f1 和 f2 是同一个 inode 的两个目录项（即它们指向同一个文件的 inode），共享 相同的索引节点（inode） 和数据块。</p>
<p>打开文件的过程：</p>
<p>每个进程在打开文件时会创建：</p>
<p>一个对应的 用户级打开文件表项（即 fd 指向它）</p>
<p>用户打开文件表项再指向 系统级打开文件表项（Open File Table）</p>
<p>系统级表项包含文件的读写偏移量（读写指针）和对 inode 的引用</p>
<p>分析选项：</p>
<p>Ⅰ. f1 和 f2 的读写指针位置保持相同</p>
<p>❌ 错误。</p>
<p>虽然 f1 和 f2 是同一个文件（硬链接），但两个进程分别打开它们时，会在系统级打开文件表中生成两个不同的表项，每个表项维护独立的文件偏移量（读写指针），所以互不影响。</p>
<p>Ⅱ. f1 和 f2 共享同一个内存索引结点</p>
<p>✅ 正确。</p>
<p>硬链接的本质就是多个目录项共享同一个 inode。即使路径不同（f1 和 f2），它们最终指向的是同一个 inode。</p>
<p>Ⅲ. fd1 和 fd2 分别指向各自的用户打开文件表中的一项</p>
<p>✅ 正确。</p>
<p>每个进程维护自己的文件描述符表（用户级文件表），fd1 和 fd2 分别是两个不同进程打开文件得到的描述符，它们自然是指向各自进程的用户打开文件表项。</p>
<p>Ⅱ 和 Ⅲ 正确，因此，正确答案为 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：inode</span>
</div>
<div class="exam-stem"><p>某文件系统中，针对每个文件，用户类别分为 4 类：安全管理员、文件主、文件主的伙伴、其他用户；访问权限分为 5 种：完全控制、执行、修改、读取、写入。若文件控制块中用二进制位串表示文件权限，为表示不同类别用户对一个文件的访问权限，则描述文件权限的位数至少应为（ ）。</p>
<p>A. 5</p>
<p>B. 9</p>
<p>C. 12</p>
<p>D. 20</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>可以把用户访问权限抽象为一个矩阵，行代表用户，列代表访问权限。这个矩阵有 4 行 5 列，1 代表 true，0 代表 false，所以需要 20 位，选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件物理结构</span>
</div>
<div class="exam-stem"><p>在文件的索引节点中存放直接索引指针 10 个，一级和二级索引指针各 1 个。磁盘块大小为 1KB，每个索引指针占 4 个字节。若某文件的索引节点已在内存中，则把该文件偏移量（按字节编址）为 1234 和 307400 处所在的磁盘块读入内存，需访问的磁盘块个数分别是（ ）。</p>
<p>A. 1、2</p>
<p>B. 1、3</p>
<p>C. 2、3</p>
<p>D. 2、4</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 混合索引：</p>
<p>其中 10 个直接索引指针指向的数据块大小为 10×1KB = 10KB。</p>
<p>每个索引指针占 4B，则每个磁盘块可存放 1KB/4B = 256 个索引指针，一级索引指针指向的数据块大小为 256×1KB = 256KB，二级索引指针指向的数据块大小为 256×256×1KB = 216KB = 64MB。</p>
<p>按字节编址，偏移量为 1234 时，因 1234B &lt; 10KB，则由直接索引指针可得到其所在的磁盘块地址。文件的索引结点已在内存中，则地址可直接得到，故仅需 1 次访盘即可。</p>
<p>偏移量为 307400 时，因 10KB+256KB &lt; 307400B &lt; 64MB，可知该偏移量的内容在二级索引指针所指向的某个磁盘块中，索引结点已在内存中，故先访盘 2 次得到文件所在的磁盘块地址，再访盘 1 次即可读出内容，故共需 3 次访盘。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：文件物理结构</span>
</div>
<div class="exam-stem"><p>文件 F 由 200 条记录组成，记录从 1 开始编号。用户打开文件后，欲将内存中的一条记录插入文件 F 中，作为其第 30 条记录。请回答下列问题，并说明理由。</p>
<p>(1) 若文件系统采用连续分配方式，每个磁盘块存放一条记录，文件 F 存储区域前后均有足够的空闲磁盘空间，则完成上述插入操作最少需要访问多少次磁盘块？F 的文件控制块内容会发生哪些改变？</p>
<p>(2) 若文件系统采用链接分配方式，每个磁盘块存放一条记录和一个链接指针，则完成上述插入操作需要访问多少次磁盘块？若每个存储块大小为 1KB，其中 4B 存放链接指针，则该文件系统支持的文件最大长度是多少？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）系统采用顺序分配方式时，插入记录需要移动其他的记录块，整个文件共有 200 条记录，要插入新记录作为第 30 条，而存储区前后均有足够的磁盘空间，且要求最少的访问存储块数，则要把文件前 29 条记录前移，若算访盘次数移动一条记录读出和存回磁盘各是一次访盘，29 条记录共访盘 58 次，存回第 30 条记录访盘 1 次，共访盘 59 次。（1 分）</p>
<p>F 的文件控制区的起始块号和文件长度的内容会因此改变。（1 分）</p>
<p>2）文件系统采用链接分配方式时，插入记录并不用移动其他记录，只需找到相应的记录，修改指针即可。插入的记录为其第 30 条记录，那么 需要找到文件系统的第 29 块，一共需要访盘 29 次，然后把第 29 块的下块地址部分赋给新块，把新块存回内存会访盘 1 次，然后修改内存中第 29 块的下块地址字段，再存回磁盘（1 分），一共访盘 31 次。（1 分）</p>
<p>4 字节共 32 位，可以寻址 232=4G 块存储块，每块的大小为 1KB，即 1024B，其中下块地址部分占 4B，数据部分占 1020B，那么该系统的文件最大长度是 4G×1020B=4080GB。（2 分）</p>
<p>【评分说明】</p>
<p>①第 1 小题的第 2 小问，若答案中不包含文件的起始地址和文件大小，则不给分。</p>
<p>②若按 1024×232B=4096GB 计算最大长度，给 1 分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：inode</span>
</div>
<div class="exam-stem"><p>在一个文件被用户进程首次打开的过程中，操作系统需要做的是（ ）。</p>
<p>A. 将文件内容读到内存中</p>
<p>B. 将文件控制块读到内存中</p>
<p>C. 修改文件控制块中的读写权限</p>
<p>D. 将文件的数据缓冲区首指针返回给用户进程</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>一个文件被用户进程首次打开即被执行了 open 操作，会把文件的 FCB 调入内存，而不会把文件内容读到内存中，只有进程希望获取文件内容的时候才会读入文件内容；C、D 明显错误，选 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：inode</span>
</div>
<div class="exam-stem"><p>若某文件系统索引结点 (inode) 中有直接地址项和间接地址项，则下列选项中，与单个文件长度无关的因素是（ ）。</p>
<p>A. 索引结点的总数</p>
<p>B. 间接地址索引的级数</p>
<p>C. 地址项的个数</p>
<p>D. 文件块大小</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>四个选项中，只有 A 选项是与单个文件长度无关的。索引结点 的总数即文件的总数，与单个文件的长度无关；间接地址级数越多、地址项数越多、文件块越大，单个文件的长度就会越大。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件物理结构</span>
</div>
<div class="exam-stem"><p>为支持 CD-ROM 中视频文件的快速随机播放，播放性能最好的文件数据块组织方式是（ ）。</p>
<p>A. 连续结构</p>
<p>B. 链式结构</p>
<p>C. 直接索引结构</p>
<p>D. 多级索引结构</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>为了实现快速随机播放，要保证最短的查询时间，即不能选取链表和索引结构，因此 连续分配方案 最优。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：inode</span>
</div>
<div class="exam-stem"><p>用户在删除某文件的过程中，操作系统不可能执行的操作是（ ）。</p>
<p>A. 删除此文件所在的目录</p>
<p>B. 删除与此文件关联的目录项</p>
<p>C. 删除与此文件对应的文件控制块</p>
<p>D. 释放与此文件关联的内存缓冲区</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>此文件所在目录下可能还存在其他文件，因此删除文件时不能（也不需要）删除文件所在的目录，而与此文件关联的目录项和文件控制块需要随着文件一同删除，同时释放文件关联的内存缓冲区。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件系统-混合索引结构</span>
</div>
<div class="exam-stem"><p>设文件索引结点中有 7 个地址项，其中 4 个地址项是直接地址索引，2 个地址项是一级间接地址索引，1 个地址项是二级间接地址索引，每个地址项大小为 4B，若磁盘索引块和磁盘数据块大小均为 256B，则可表示的单个文件最大长度是（）。</p>
<p>A. 33KB</p>
<p>B. 519KB</p>
<p>C. 1057KB</p>
<p>D. 1651KB</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>每个磁盘索引块和磁盘数据块大小均为 256B，每个磁盘索引块有 256/4=64 个地址项。因此，4 个直接地址索引指向的数据块大小为 4×256B；2 个一级间接索引包含的直接地址索引数为 2×(256/4)，即其指向的数据块大小为 2×(256/4)×256B。1 个二级间接索引所包含的直接地址索引数为 (256/4)×(256/4)，即其所指向的数据块大小为 (256/4)×(256/4)×256B。即 7 个地址项所指向的数据块总大小为 4×256+2×(256/4)×256+(256/4)×(256/4)×256=1082368B=1057KB。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件系统-软链接与硬链接（引用计数）</span>
</div>
<div class="exam-stem"><p>设文件 F1 的当前引用计数值为 1，先建立 F1 的符号链接（软链接）文件 F2，再建立 F1 的硬链接文件 F3，然后删除 F1。此时，F2 和 F3 的引用计数值分别是（）。</p>
<p>A. 0、1</p>
<p>B. 1、1</p>
<p>C. 1、2</p>
<p>D. 2、1</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>符号链接是一个单独的文件，创建时它的引用计数值为 1；建立硬链接时，源文件引用计数值加 1。删除文件时，删除操作对于符号链接是不可见的，这并不影响文件系统，当以后再通过符号链接访问时，发现文件不存在，直接删除符号链接；但对于硬链接则不可以直接删除，引用计数值减 1，若值不为 0，则不能删除此文件，因为还有其他硬链接指向此文件。</p>
<p>当建立 F2 时，F1 和 F2 的引用计数值都为 1。当再建立 F3 时，F1 和 F3 的引用计数值就都变成了 2。当后来删除 F1 时，F3 的引用计数值为 2-1 = 1，F2 的引用计数值一直不变。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件系统-物理结构（索引结构）</span>
</div>
<div class="exam-stem"><p>下列文件物理结构中，适合随机访问且易于文件扩展的是（）。</p>
<p>A. 连续结构</p>
<p>B. 索引结构</p>
<p>C. 链式结构且磁盘块定长</p>
<p>D. 链式结构且磁盘块变长</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>文件的物理结构包括连续、链式、索引三种，其中链式结构不能实现随机访问，连续结构的文件不易于扩展。因此随机访问且易于扩展是索引结构的特性。</p></div></div></details>
</div>
</div>"""

BODIES["ch4-2"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 15 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：虚拟页式管理、地址翻译</span>
</div>
<div class="exam-stem"><p>某 32 位系统采用基于二级页表的请求分页存储管理方式，按字节编址，页目录项和页表项长度均为 4 字节，虚拟地址结构如下所示。</p>
<p>页目录号（10 位）  页号（10 位）  页内偏移量（12 位）</p>
<p>某 C 程序中数组 a[1024][1024]的起始虚拟地址为 1080 0000H，数组元素占 4 字节，该程序运行时，其进程的页目录起始物理地址为 0020 1000H，请回答下列问题。</p>
<p>(1) 数组元素 a[1][2]的虚拟地址是什么？对应的页目录号和页号分别是什么？对应的页目录项的物理地址是什么？若该目录项中存放的页框号为 00301H，则 a[1][2]所在页对应的页表项的物理地址是什么？</p>
<p>(2) 数组 a 在虚拟地址空间中所占区域是否必须连续？在物理地址空间中所占区域是否必须连续？</p>
<p>(3) 已知数组 a 按行优先方式存放，若对数组 a 分别按行遍历和按列遍历，则哪一种遍历方式的局部性更好？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1） ①页面大小= 2^12 B = 4096B = 4KB。每个数组元素 4B，每个页面可以存放 4KB/4B= 1024 个数组元素，正好是数组的一行，数组 a 按行优先方式存放。10800000H 的虚 页号为 10800H，因此 a[0] 行存放在虚页号为 10800H 的页面中，a[1] 行存放在页号 为 10801H 的页面中。a[1][2] 的虚拟地址为 10801000H+4×2=10801008H。</p>
<p>②转换为二进制 0001 0000 1000 0000 0001 0000 0000 1000，根据虚拟地址结构可知，对 应的页目录号为 042H，页号为 001H。</p>
<p>③进程的页目录表起始地址为 00201000H，每个页目录项长 4B，因此 042H 号页目录 项的物理地址是 00201000H+4×42H=00201108H。</p>
<p>④页目录项存放的页框号为 00301H，二级页表的起始地址为 00301000H，因此 a[1][2] 所在页的页号为 001H，每个页表项 4B，因此对应的页表项物理地址是 00301000H + 001H×4 = 00301004H。</p>
<p>2）根据数组的随机存取特点，数组 a 在虚拟地址空间中所占的区域必须连续，由于数组 a 不止占用一页，相邻逻辑页在物理上不一定相邻，因此数组 a 在物理地址空间中所占的 区域可以不连续。</p>
<p>3）由 1）可知每个页面正好可以存放一整行的数组元素，“按行优先方式存放”意味着数 组的同一行的所有元素都存放在同一个页面中，同一列的各个元素都存放在不同的页面 中，因此数组 a 按行遍历的局部性较好。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：目录、inode</span>
</div>
<div class="exam-stem"><p>某文件系统的目录项由文件名和索引结点号构成。若每个目录项长度为 64 字节，其中 4 字节存放索引结点号，60 字节存放文件名。文件名由小写英文字母构成，则该文件系统能创建的文件数量的上限为（ ）。</p>
<p>A. 2^26</p>
<p>B. 2^32</p>
<p>C. 2^60</p>
<p>D. 2^64</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在总长为 64 字节的目录项中，索引结点占 4 字节，即 32 位。不同目录下的文件的文件名可以相同，所以在考虑系统创建最多文件数量时，只需考虑索引结点的个数，即创建文件数量上限 = 索引结点数量上限。整个系统中最多存储 2^32 个索引结点，因此整个系统最多可以表示 2^32 个文件，选项 B 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：地址翻译、页表</span>
</div>
<div class="exam-stem"><p>某计算机主存按字节编址，采用二级分页存储管理，地址结构如下所示：</p>
<p>虚拟地址 20501225H 对应的页目录号、页号分别是（ ）。</p>
<p>A. 081H、101H</p>
<p>B. 081H、401H</p>
<p>C. 201H、101H</p>
<p>D. 201H、401H</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>题中给出的是十六进制地址，首先将它转化为二进制地址，然后用二进制地址去匹配题中对应的地址结构。转换为进制地址和地址结构的对应关系如下所示。</p>
<p>2050 1225H = 0010 0000 01010000 00010010 00100101</p>
<p>前 10 位、1120 位、2132 位分别对应页目录号、页号和页内偏移。把页目录号、页号单独拿出，转换为十六进制时缺少的位数在高位补零，0000 1000 0001、0001 0000 0001 分别对应 081H、101H，选项 A 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：地址翻译、clock算法</span>
</div>
<div class="exam-stem"><p>请根据题 44 图给出的虚拟存储管理方式，回答下列问题。</p>
<p>(1) 某虚拟地址对应的页目录号为 6，在相应的页表中对应的页号为 6，页内偏移量为 8，该虚拟地址的十六进制表示是什么？</p>
<p>(2) 寄存器 PDBR 用于保存当前进程的页目录起始地址，该地址是物理地址还是虚拟地址？进程切换时，PDBR 的内容是否会变化？说明理由。同一进程的线程切换时，PDBR 的内容是否会变化？说明理由。</p>
<p>(3) 为了支持改进型 CLOCK 置换算法，需要在页表项中设置哪些字段？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）由图可知，地址总长度为 32 位，高 20 位为虚页号，低 12 位为页内地址，且虚页号高 10 位为页目录号，低 10 位为页号。十六进制表示为 01806008H。</p>
<p>2）PDBR 为页目录基址地址寄存器（Page-Directory Base Register），其存储页目录表物理内存基地址。进程切换时，PDBR 的内容会变化；同一进程的线程切换时，PDBR 的内容不会变化。每个进程的地址空间、页目录和 PDBR 的内容存在一一对应的关系。进程切换时，地址空间发生了变化，对应的页目录及其起始地址也相应变化，因此需要用进程切换后当前进程的页目录起始地址刷新 PDBR。同一进程中的线程共享该进程的地址空间，其线程发生切换时，地址空间不变，线程使用的页目录不变，因此 PDBR 的内容也不变。</p>
<p>3）改进型 Clock 置换算法需要用到使用位和修改位，故需要设置访问字段（使用位）和修改字段（脏位）。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页表、地址翻译、中断IO</span>
</div>
<div class="exam-stem"><p>假定题 44 给出的计算机 M 采用二级分页虚拟存储管理方式，虚拟地址格式如下：</p>
<p>| 页目录号（10 位） | 页表索引（10 位） | 页内偏移量（12 位） |</p>
<p>请针对题 43 的函数 f1 和题 44 中的机器指令代码，回答下列问题。</p>
<p>(1) 函数 f1 的机器指令代码占多少页？</p>
<p>(2) 取第 1 条指令（push ebp）时，若在进行地址变换的过程中需要访问内存中的页目录和页表，则会分别访问它们各自的第几个表项（编号从 0 开始）？</p>
<p>(3) M 的 I/O 采用中断控制方式。若进程 P 在调用 f1 之前通过 scanf() 获取 n 的值，则在执行 scanf() 的过程中，进程 P 的状态会如何变化？CPU 是否会进入内核态？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）函数 1 的代码段中所有指令的虚拟地址的高 20 位相同，因此 1 的机器指令代码在同 一页中，仅占用 1 页。（1 分）页目录号用于寻找页目录的表项，该表项包含页表的位置。页表 索引用于寻找页表的表项，该表项包含页的位置。</p>
<p>2）push ebp 指令的虚拟地址的最高 10 位（页目录号）为 0000000001，中间 10 位（页 表索引）为 0000000001，所以，取该指令时访问了页目录的第 1 个表项，（1 分）在对应的页 表中访问了第 1 个表项。（1 分）</p>
<p>3）在执行 scanf0 的过程中，进程 P 因等待输入而从执行态变为阻塞态。（1 分）输入结束 时，P 被中断处理程序唤醒，变为就绪态。（1 分）P 被调度程序调度，变为运行态。（1 分）CPU 状态会从用户态变为内核态。（1 分）</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：inode、文件链接</span>
</div>
<div class="exam-stem"><p>若文件 f1 的硬链接为 f2，两个进程分别打开 f1 和 f2，获得对应的文件描述符为 fd1 和 fd2，则下列叙述中，正确的是（ ）。</p>
<p>Ⅰ. f1 和 f2 的读写指针位置保持相同</p>
<p>Ⅱ. f1 和 f2 共享同一个内存索引结点</p>
<p>Ⅲ. fd1 和 fd2 分别指向各自的用户打开文件表中的一项</p>
<p>A. 仅Ⅲ</p>
<p>B. 仅Ⅱ、Ⅲ</p>
<p>C. 仅Ⅰ、Ⅱ</p>
<p>D. Ⅰ、Ⅱ和Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>背景知识：</p>
<p>硬链接：f1 和 f2 是同一个 inode 的两个目录项（即它们指向同一个文件的 inode），共享 相同的索引节点（inode） 和数据块。</p>
<p>打开文件的过程：</p>
<p>每个进程在打开文件时会创建：</p>
<p>一个对应的 用户级打开文件表项（即 fd 指向它）</p>
<p>用户打开文件表项再指向 系统级打开文件表项（Open File Table）</p>
<p>系统级表项包含文件的读写偏移量（读写指针）和对 inode 的引用</p>
<p>分析选项：</p>
<p>Ⅰ. f1 和 f2 的读写指针位置保持相同</p>
<p>❌ 错误。</p>
<p>虽然 f1 和 f2 是同一个文件（硬链接），但两个进程分别打开它们时，会在系统级打开文件表中生成两个不同的表项，每个表项维护独立的文件偏移量（读写指针），所以互不影响。</p>
<p>Ⅱ. f1 和 f2 共享同一个内存索引结点</p>
<p>✅ 正确。</p>
<p>硬链接的本质就是多个目录项共享同一个 inode。即使路径不同（f1 和 f2），它们最终指向的是同一个 inode。</p>
<p>Ⅲ. fd1 和 fd2 分别指向各自的用户打开文件表中的一项</p>
<p>✅ 正确。</p>
<p>每个进程维护自己的文件描述符表（用户级文件表），fd1 和 fd2 分别是两个不同进程打开文件得到的描述符，它们自然是指向各自进程的用户打开文件表项。</p>
<p>Ⅱ 和 Ⅲ 正确，因此，正确答案为 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：磁盘格式化</span>
</div>
<div class="exam-stem"><p>下列选项中，磁盘逻辑格式化程序所做的工作是（ ）。</p>
<p>Ⅰ. 对磁盘进行分区</p>
<p>Ⅱ. 建立文件系统的根目录</p>
<p>Ⅲ. 确定磁盘扇区校验码所占位数</p>
<p>Ⅳ. 对保存空闲磁盘块信息的数据结构进行初始化</p>
<p>A. 仅Ⅱ</p>
<p>B. 仅Ⅱ、Ⅳ</p>
<p>C. 仅Ⅲ、Ⅳ</p>
<p>D. 仅Ⅰ、Ⅱ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>一个新的磁盘是一个空白盘，必须分成扇区以便磁盘控制器能读和写，这个过程称为 物理格式化。低级格式化为磁盘的每个扇区采用特别的数据结构，包括校验码，III 错误。为了使用磁盘存储文件，操作系统还需要将其数据结构记录在磁盘上。这分为两步。第一步是将磁盘分为由一个或多个柱面组成的分区，每个分区可以作为一个独立的磁盘，I 错误。在分区之后，第二步是 逻辑格式化（创建文件系统）。在这一步，操作系统将初始的文件系统数据结构存储到磁盘上。这些数据结构包括空闲和已分配的空间和一个初始 为空的目录，II、IV 正确。所以选 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 47 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：目录、外存空间管理</span>
</div>
<div class="exam-stem"><p>某磁盘文件系统使用链接分配方式组织文件，簇大小为 4KB。目录文件的每个目录项包括文件名和文件的第一个簇号，其他簇号存放在文件分配表 FAT 中。</p>
<p>(1) 假定目录树如下图所示，各文件占用的簇号及顺序如下表所示，其中 dir、dir1 是目录，file1、file2 是用户文件。请给出所有目录文件的内容。</p>
<p>[图表] dir dir1 file1 file2 文件名 簇号 dir 1 dir1 48 file1 100、106、108 file2 200、201、202</p>
<p>(2) 若 FAT 的每个表项仅存放簇号，占 2 个字节，则 FAT 的最大长度为多少字节？该文件系统支持的文件长度最大是多少？</p>
<p>(3) 系统通过目录文件和 FAT 实现对文件的按名存取，说明 file1 的 106、108 两个簇号分别存放在 FAT 的哪个表项中。</p>
<p>(4) 假设仅 FAT 和 dir 目录文件已读入内存，若需将文件 dir/dir1/file1 的第 5000 个字节读入内存，则要访问哪几个簇？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）两个目录文件 dir 和 dirl 的内容如下表所示。（3 分）</p>
<p>[图表] dir1 48 文件名 簇号 dir 目录文件 file1 100 文件名 簇号 dir1 目录文件 file2 200</p>
<p>【评分说明】每个目录项的内容正确给 1 分，共 3 分。</p>
<p>2）由于 FAT 的簇号为 2 个字节，即 16 比特，因此在 FAT 表中最多允许 2¹⁶（65536）个表项，一个 FAT 文件最多包含 2¹⁶（65536）个簇。FAT 的最大长度为 2¹⁶×2B=128KB。（1 分）文件的最大长度是 2¹⁶×4KB=256MB。（1 分）</p>
<p>【评分说明】若考生考虑到文件结束标志、坏块标志等，且答案正确，同样给分。</p>
<p>3）在 FAT 的每个表项中存放下一个簇号。file1 的簇号 106 存放在 FAT 的 100 号表项中，（1 分）簇号 108 存放在 FAT 的 106 号表项中。（1 分）</p>
<p>4）先在 dir 目录文件里找到 dir1 的簇号，然后读取 48 号簇，得到 dir1 目录文件，接着找到 file1 的第一个簇号，据此在 FAT 里查找 file1 的第 5000 个字节所在的簇号，最后访问磁盘中的该簇。因此，需要访问目录文件 dir1 所在的 48 号簇，（1 分）及文件 file1 的 106 号簇。（1 分）</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页表、虚拟页式管理</span>
</div>
<div class="exam-stem"><p>某计算机系统按字节编址，采用二级页表的分页存储管理方式，虚拟地址格式如下所示：</p>
<p>页目录号（10 位）页表索引（10 位）页内偏移量（12 位）</p>
<p>请回答下列问题。</p>
<p>(1) 页和页框的大小各为多少字节？进程的虚拟地址空间大小为多少页？</p>
<p>(2) 假定页目录项和页表项均占 4 个字节，则进程的页目录和页表共占多少页？要求写出计算过程。</p>
<p>(3) 若某指令周期内访问的虚拟地址为 0100 0000H 和 0111 2048H，则进行地址转换时共访问多少个二级页表？要求说明坪由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）在分页存储管理方式 中，将用户程序的地址空间分为若干固定大小的区域，称为“页”或“页面”。相应地，将内存空间分为若干物理块或页框（frame），页和页框大小相同。因此，页和页框大小均为 212 B = 4 KB。进程的虚拟地址空间大小为 232/212=220 页。</p>
<p>2） (210×4)/212 （页目录所占页数）+ (220×4)/212 （页表所占页数）= 1025 页。</p>
<p>3）需要访问一个二级页表。因为虚拟地址 01000000H 和 01112048H 的最高 10 位的值都是 4，页目录号相同，访问的是同一个二级页表。</p>
<p>【评分说明】用其他方法计算，思路和结果正确同样给分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页表、虚拟页式管理</span>
</div>
<div class="exam-stem"><p>某计算机主存按字节编址，逻辑地址和物理地址都是 32 位，页表项大小为 4 字节。请回答下列问题。</p>
<p>(1) 若使用一级页表的分页存储管理方式，逻辑地址结构为：</p>
<p>[图表] 页号（20 位） 页内偏移量（12 位）</p>
<p>则页的大小是多少字节？页表最大占用多少字节？</p>
<p>(2) 若使用二级页表的分页存储管理方式，逻辑地址结构为：</p>
<p>[图表] 页目录号（10 位） 页表索引（10 位） 页内偏移量（12 位）</p>
<p>设逻辑地址为 LA，请分别给出其对应的页目录号和页表索引的表达式。</p>
<p>(3) 采用 (1) 中的分页存储管理方式，一个代码段起始逻辑地址为 0000 8000H，其长度为 8KB，被装载到从物理地址 0090 0000H 开始的连续主存空间中。页表从主存 0020 0000H 开始的物理地址处连续存放，如下图所示（地址大小自下向上递增）。请计算出该代码段对应的两个页表项的物理地址、这两个页表项中的页框号以及代码页面 2 的起始物理地址。</p>
<p>[图表] 页框号 2 物理地址 2 页框号 1 物理地址 1 0020 0000H 页表 代码页面 1 代码页面 2 物理地址 3 0090 0000H</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）因为主存按字节编址，页内偏移量是 12 位，所以页大小为 212 B= 4 KB。（1 分）</p>
<p>页表项数为 220 ，故该一级页表最大为 220×4 B = 4 MB。（2 分）</p>
<p>2）页目录号可表示为：(((unsigned int)(LA)) &gt;&gt; 22) &amp; 0x3FF。（1 分）</p>
<p>页表索引可表示为：(((unsigned int)(LA)) &gt;&gt; 12) &amp; 0x3FF。（1 分）</p>
<p>【评分说明】</p>
<p>①页目录号也可以写成 (unsigned int)(LA) &gt; 22；如果两个表达式没有对 LA 进行类型转换，同样给分。</p>
<p>②如果用除法和其他开销很大的运算方法，但对基本原理是理解的，同样给分。</p>
<p>③参考答案给出的是 C 语言的描述，用其他语言（包括自然语言）正确地表述了，同样给分。</p>
<p>3）代码页面 1 的逻辑地址为 00008000H，表明其位于第 8 个页的位置，对应页表中的第 8 个页表项，所以第 8 个页表项的物理地址 = 页表起始地址 + 8×页表项的字节数 = 00200000H + 8×4 = 00200020H。由此可得如下图所示的答案。（3 分）</p>
<p>[图表] 00901H 00900H 0020 0024H 0020 0020H 代码页面2 代码页面1 0090 1000H 0090 0000H 页表</p>
<p>【评分说明】共 5 个答数。物理地址 1 和物理地址 2 共 1 分；页框号 1 和页框号 2 共 1 分；物理地址 3 给 1 分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：inode</span>
</div>
<div class="exam-stem"><p>用户在删除某文件的过程中，操作系统不可能执行的操作是（ ）。</p>
<p>A. 删除此文件所在的目录</p>
<p>B. 删除与此文件关联的目录项</p>
<p>C. 删除与此文件对应的文件控制块</p>
<p>D. 释放与此文件关联的内存缓冲区</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>此文件所在目录下可能还存在其他文件，因此删除文件时不能（也不需要）删除文件所在的目录，而与此文件关联的目录项和文件控制块需要随着文件一同删除，同时释放文件关联的内存缓冲区。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：文件系统-物理结构（连续/链式/索引）、FCB 存储方式</span>
</div>
<div class="exam-stem"><p>某文件系统为一级目录结构，文件的数据一次性写入磁盘，已写入的文件不可修改，但可多次创建新文件。请回答如下问题∶</p>
<p>(1) 在连续、链式、索引三种（补全）文件的数据块组织方式中。哪种更合适？要求说明理由。为定位文件数据块，需要在 FCB 中设计哪些相关描述字段？</p>
<p>(2) 为快速找到文件，对于 FCB，是集中存储好，还是与对应的文件数据块连续存储好？要求说明理由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 连续结构更合适。因为文件一次性写入、不可修改，不存在插入问题，连续结构可满足一次性写入磁盘，且减少了其他不必要的空间开销，顺序查找读取速度最快、支持随机访问。FCB 中需设计文件数据块的起始块号和文件长度（块数）等字段。</p>
<p>(2) FCB 集中存储好。目录存放在磁盘上，检索目录需访问磁盘，速度较慢；集中存储将文件控制块集中存放，可减少目录所占磁盘块数，从而减少检索目录时的磁盘 I/O 次数和磁头移动次数，加快文件检索速度。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件系统-当前工作目录</span>
</div>
<div class="exam-stem"><p>设置当前工作目录的的主要目的是（）。</p>
<p>A. 节省外存空间</p>
<p>B. 节省内存空间</p>
<p>C. 加快文件的检索速度</p>
<p>D. 加快文件的读/写速度</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>当一个文件系统含有多级目录时，每访问一个文件，都要使用从树根开始到树叶为止、包括各中间结点名的全路径名。当前目录又称工作目录，进程对各个文件的访问都相对于当前目录进行，而不需要从根目录一层一层的检索，加快了文件的检索速度。选项 A 和 B 都与相对目录无关；选项 D，文件的读/写速度取决于磁盘的性能。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：内存管理-二级页表与页目录表</span>
</div>
<div class="exam-stem"><p>某计算机采用二级页表的分页存储管理方式，按字节编址，页大小为 2^10 B（补全），页表项大小为 2B，逻辑地址结构为 <code>| 页目录号 | 页号 | 页内偏移量 |</code>。逻辑地址空间大小为 2^16 页（补全），则表示整个逻辑地址空间的页目录表中包含表项的个数至少是（）。</p>
<p>A. 64</p>
<p>B. 128</p>
<p>C. 256</p>
<p>D. 512</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>页大小为 2^10 B，页表项大小为 2B，故一页可以存放 2^9 个页表项；逻辑地址空间大小为 2^16 页，即共需 2^16 个页表项，则需要 2^7 个页面保存页表项，即页目录表中包含表项的个数至少是 128（补全）。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件系统-软链接与硬链接（引用计数）</span>
</div>
<div class="exam-stem"><p>设文件 F1 的当前引用计数值为 1，先建立 F1 的符号链接（软链接）文件 F2，再建立 F1 的硬链接文件 F3，然后删除 F1。此时，F2 和 F3 的引用计数值分别是（）。</p>
<p>A. 0、1</p>
<p>B. 1、1</p>
<p>C. 1、2</p>
<p>D. 2、1</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>符号链接是一个单独的文件，创建时它的引用计数值为 1；建立硬链接时，源文件引用计数值加 1。删除文件时，删除操作对于符号链接是不可见的，这并不影响文件系统，当以后再通过符号链接访问时，发现文件不存在，直接删除符号链接；但对于硬链接则不可以直接删除，引用计数值减 1，若值不为 0，则不能删除此文件，因为还有其他硬链接指向此文件。</p>
<p>当建立 F2 时，F1 和 F2 的引用计数值都为 1。当再建立 F3 时，F1 和 F3 的引用计数值就都变成了 2。当后来删除 F1 时，F3 的引用计数值为 2-1 = 1，F2 的引用计数值一直不变。</p></div></div></details>
</div>
</div>"""

BODIES["ch4-3"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 25 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：同步原则</span>
</div>
<div class="exam-stem"><p>下列准则中，实现临界区互斥机制必须遵循的是（ ）。</p>
<p>Ⅰ、两个进程不能同时进入临界区</p>
<p>Ⅱ、允许进程访问空闲的临界资源</p>
<p>Ⅲ、进程等待进入临界区的时间是有限的</p>
<p>Ⅳ、不能进入临界区的执行态进程立即放弃 CPU</p>
<p>A. 仅Ⅰ、Ⅳ</p>
<p>B. 仅Ⅱ、Ⅲ</p>
<p>C. 仅Ⅰ、Ⅱ、Ⅲ</p>
<p>D. 仅Ⅰ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>实现临界区互斥需满足多个 同步原则。“忙则等待”准则，即两个进程不能同时访问临界区，Ⅰ 正确。 “空闲让进”准则，若临界区空闲，则允许其他进程访问，Ⅱ 正确。 “有限等待” 准则，即进程应该在有限时间内访问临界区，Ⅲ 正确。Ⅰ、Ⅱ 和 Ⅲ 是互斥机制必须遵循的 原则。Ⅳ 是“让权等待”准则，不一定非得实现，如皮特森算法。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：目录、inode</span>
</div>
<div class="exam-stem"><p>某文件系统的目录项由文件名和索引结点号构成。若每个目录项长度为 64 字节，其中 4 字节存放索引结点号，60 字节存放文件名。文件名由小写英文字母构成，则该文件系统能创建的文件数量的上限为（ ）。</p>
<p>A. 2^26</p>
<p>B. 2^32</p>
<p>C. 2^60</p>
<p>D. 2^64</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在总长为 64 字节的目录项中，索引结点占 4 字节，即 32 位。不同目录下的文件的文件名可以相同，所以在考虑系统创建最多文件数量时，只需考虑索引结点的个数，即创建文件数量上限 = 索引结点数量上限。整个系统中最多存储 2^32 个索引结点，因此整个系统最多可以表示 2^32 个文件，选项 B 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 44 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：机械硬盘、CHS地址、IO软件层次</span>
</div>
<div class="exam-stem"><p>某计算机系统中的磁盘有 300 个柱面，每个柱面有 10 个磁道，每个磁道有 200 个扇区，扇区大小为 512B。文件系统的每个簇包含 2 个扇区。请回答下列问题：</p>
<p>(1) 磁盘的容量是多少？</p>
<p>(2) 假设磁头在 85 号柱面上，此时有 4 个磁盘访问请求，簇号分别为 100260、60005、101660 和 110560。若采用最短寻道时间优先 (SSTF) 调度算法，则系统访问簇的先后次序是什么？</p>
<p>(3) 第 100530 簇在磁盘上的物理地址是什么？将簇号转换成磁盘物理地址的过程是由 I/O 系统的什么程序完成的？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）磁盘容量 = 磁盘的柱面数每个柱面的磁道数每个磁道的扇区数每个扇区的大小 =</p>
<p>(300×10×200×512/1024)KB=3×10^5KB</p>
<p>。</p>
<p>2）磁头在 85 号柱面上，对 SSTF 算法而言，总是访问当前柱面距离最近的地址。注意每 个簇包含 2 个扇区，通过计算得到，85 号柱面对应的簇号为 85000～85999。通过比较得 出，系统最先访问离 85000～85999 最近的 100260，随后访问离 100260 最近的 101660， 然后访问 110560，最后访问 60005。顺序为 100260、101660、110560、60005。</p>
<p>3）参考 CHS 地址，第 100530 簇在磁盘上的物理地址由其所在的柱面号、磁道号、扇区号构成。</p>
<p>柱面号= ⌊簇号/每个柱面的簇数⌋ = ⌊100530/(10×200/2)⌋ = 100。</p>
<p>磁道号 = ⌊(簇号%每个柱面的簇数)/每个磁道的簇数⌋ = ⌊530/(200/2)⌋ = 5。</p>
<p>扇区号 = 扇区地址%每个磁道的扇区数 = (530×2) % 200 = 60。</p>
<p>将簇号转换成磁盘物理地址的过程由磁盘驱动程序完成。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：外存空间管理</span>
</div>
<div class="exam-stem"><p>下列选项中，可用于文件系统管理空闲磁盘块的数据结构是（ ）。</p>
<p>Ⅰ. 位图</p>
<p>Ⅱ. 索引结点</p>
<p>Ⅲ. 空闲磁盘块链</p>
<p>Ⅳ. 文件分配表 (FAT)</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅰ、Ⅲ、Ⅳ</p>
<p>C. 仅Ⅰ、Ⅲ</p>
<p>D. 仅Ⅱ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>传统的文件系统 管理空间磁盘的方法 包括空闲表法、空闲链表法、位示图和成组链接法，Ⅰ、Ⅲ 正确。文件分配表（FAT）的表项与物理磁盘块一一对应，并且可以用一个特殊的数字 -1 表示文件的最后一块，用 -2 表示这个磁盘块是空闲的（当然，规定用 -3、-4 来表示也是可行的）。因此文件分配表（FAT）不仅记录了文件中各个块的先后链接关系，同时还标记了空闲的磁盘块，操作系统可以通过 FAT 对文件存储空间进行管理，Ⅳ正确。索引结点是操作系统为了实现文件名与文件信息分开而设计的数据结构，存储了文件描述信息，索引结点属于文件目录管理部分的内容，Ⅱ错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：文件系统、文件物理结构</span>
</div>
<div class="exam-stem"><p>某文件系统采用索引节点存放文件的属性和地址信息，簇大小为 4KB。每个文件索引节点占 64B，有 11 个地址项，其中直接地址项 8 个，一级、二级和三级间接地址项各 1 个，每个地址项长度为 4B。请回答下列问题。</p>
<p>(1) 该文件系统能支持的最大文件长度是多少？（给出计算表达式即可）</p>
<p>(2) 文件系统用 1M（1M= 2^20 ）个簇存放文件索引节点，用 512M 个簇存放文件数据。若一个图像文件的大小为 5600B，则该文件系统最多能存放多少个这样的图像文件？</p>
<p>(3) 若文件 F1 的大小为 6KB，文件 F2 的大小为 40KB，则该文件系统获取 F1 和 F2 最后一个簇的簇号需要的时间是否相同？为什么？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）簇大小为 4KB，每个地址项长度为 4B，故每簇有 4KB/4B = 1024 个地址项。最大文件的物理块数可达</p>
<p>8+1×1024+1×1024²+1×1024³</p>
<p>，每个物理块（簇）大小为 4KB，故最大文件长度为</p>
<p>(8+1×1024+1×1024²+1×1024³)×4KB=32KB+4MB+4GB+4TB</p>
<p>。</p>
<p>2）文件索引节点总个数为 1M×4KB/64B=64M，5600B 的文件占 2 个簇，512M 个簇可存放的文件总个数为 512M/2=256M。可表示的文件总个数受限于文件索引节点总个数，故能存储 64M 个大小为 5600B 的图像文件。</p>
<p>3）文件 F1 的大小为</p>
<p>6KB&lt;4KB×8=32KB</p>
<p>，故获取文件 F1 的最后一个簇的簇号只需要访问索引节点的直接地址项。文件 F2 的大小为 40KB，</p>
<p>4KB×8&lt;40KB&lt;4KB×8+4KB×1024</p>
<p>，故获取 F2 的最后一个簇的簇号还需要读一级索引表。综上，需要的时间不相同。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：inode</span>
</div>
<div class="exam-stem"><p>某文件系统中，针对每个文件，用户类别分为 4 类：安全管理员、文件主、文件主的伙伴、其他用户；访问权限分为 5 种：完全控制、执行、修改、读取、写入。若文件控制块中用二进制位串表示文件权限，为表示不同类别用户对一个文件的访问权限，则描述文件权限的位数至少应为（ ）。</p>
<p>A. 5</p>
<p>B. 9</p>
<p>C. 12</p>
<p>D. 20</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>可以把用户访问权限抽象为一个矩阵，行代表用户，列代表访问权限。这个矩阵有 4 行 5 列，1 代表 true，0 代表 false，所以需要 20 位，选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：磁盘格式化</span>
</div>
<div class="exam-stem"><p>下列选项中，磁盘逻辑格式化程序所做的工作是（ ）。</p>
<p>Ⅰ. 对磁盘进行分区</p>
<p>Ⅱ. 建立文件系统的根目录</p>
<p>Ⅲ. 确定磁盘扇区校验码所占位数</p>
<p>Ⅳ. 对保存空闲磁盘块信息的数据结构进行初始化</p>
<p>A. 仅Ⅱ</p>
<p>B. 仅Ⅱ、Ⅳ</p>
<p>C. 仅Ⅲ、Ⅳ</p>
<p>D. 仅Ⅰ、Ⅱ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>一个新的磁盘是一个空白盘，必须分成扇区以便磁盘控制器能读和写，这个过程称为 物理格式化。低级格式化为磁盘的每个扇区采用特别的数据结构，包括校验码，III 错误。为了使用磁盘存储文件，操作系统还需要将其数据结构记录在磁盘上。这分为两步。第一步是将磁盘分为由一个或多个柱面组成的分区，每个分区可以作为一个独立的磁盘，I 错误。在分区之后，第二步是 逻辑格式化（创建文件系统）。在这一步，操作系统将初始的文件系统数据结构存储到磁盘上。这些数据结构包括空闲和已分配的空间和一个初始 为空的目录，II、IV 正确。所以选 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：外存空间管理</span>
</div>
<div class="exam-stem"><p>某文件系统的簇和磁盘扇区大小分别为 1KB 和 512B。若一个文件的大小为 1026B，则系统分配给该文件的磁盘空间大小是（ ）。</p>
<p>A. 1026B</p>
<p>B. 1536B</p>
<p>C. 1538B</p>
<p>D. 2048B</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在文件系统中，磁盘空间 以簇为单位 分配，每个簇的大小为 1KB（1024B）。而磁盘扇区大小为 512B，但分配时只考虑簇的整数倍。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：动态分区分配</span>
</div>
<div class="exam-stem"><p>某计算机按字节编址，其动态分区内存管理采用最佳适应算法，每次分配和回收内存后都对空闲分区链重新排序。当前空闲分区信息如下表所示。</p>
<div class="table-wrap"><table><thead><tr>
<th>分区起始地址</th><th>20K</th><th>500K</th><th>1000K</th><th>200K</th>
</tr></thead><tbody>
<tr><td>分区大小</td><td>40KB</td><td>80KB</td><td>100KB</td><td>200KB</td></tr>
</tbody></table></div>
<p>回收起始地址为 60K、大小为 140KB 的分区后，系统中空闲分区的数量、空闲分区链第一个分区的起始地址和大小分别是（ ）。</p>
<p>A. 3、20K、380KB</p>
<p>B. 3、500K、80KB</p>
<p>C. 4、20K、180KB</p>
<p>D. 4、500K、80KB</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>参考 动态内存内存回收过程，回收起始地址为 60K、大小为 140KB 的分区时，它与表中第一个分区和第四个分区合并，成为起始地址为 20K、大小为 380KB 的分区，剩余 3 个空闲分区。在回收内存后，算法会对空闲分区链按分区大小由小到大进行排序，表中的第二个分区排第一。所以选择 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 47 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：目录、外存空间管理</span>
</div>
<div class="exam-stem"><p>某磁盘文件系统使用链接分配方式组织文件，簇大小为 4KB。目录文件的每个目录项包括文件名和文件的第一个簇号，其他簇号存放在文件分配表 FAT 中。</p>
<p>(1) 假定目录树如下图所示，各文件占用的簇号及顺序如下表所示，其中 dir、dir1 是目录，file1、file2 是用户文件。请给出所有目录文件的内容。</p>
<p>[图表] dir dir1 file1 file2 文件名 簇号 dir 1 dir1 48 file1 100、106、108 file2 200、201、202</p>
<p>(2) 若 FAT 的每个表项仅存放簇号，占 2 个字节，则 FAT 的最大长度为多少字节？该文件系统支持的文件长度最大是多少？</p>
<p>(3) 系统通过目录文件和 FAT 实现对文件的按名存取，说明 file1 的 106、108 两个簇号分别存放在 FAT 的哪个表项中。</p>
<p>(4) 假设仅 FAT 和 dir 目录文件已读入内存，若需将文件 dir/dir1/file1 的第 5000 个字节读入内存，则要访问哪几个簇？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）两个目录文件 dir 和 dirl 的内容如下表所示。（3 分）</p>
<p>[图表] dir1 48 文件名 簇号 dir 目录文件 file1 100 文件名 簇号 dir1 目录文件 file2 200</p>
<p>【评分说明】每个目录项的内容正确给 1 分，共 3 分。</p>
<p>2）由于 FAT 的簇号为 2 个字节，即 16 比特，因此在 FAT 表中最多允许 2¹⁶（65536）个表项，一个 FAT 文件最多包含 2¹⁶（65536）个簇。FAT 的最大长度为 2¹⁶×2B=128KB。（1 分）文件的最大长度是 2¹⁶×4KB=256MB。（1 分）</p>
<p>【评分说明】若考生考虑到文件结束标志、坏块标志等，且答案正确，同样给分。</p>
<p>3）在 FAT 的每个表项中存放下一个簇号。file1 的簇号 106 存放在 FAT 的 100 号表项中，（1 分）簇号 108 存放在 FAT 的 106 号表项中。（1 分）</p>
<p>4）先在 dir 目录文件里找到 dir1 的簇号，然后读取 48 号簇，得到 dir1 目录文件，接着找到 file1 的第一个簇号，据此在 FAT 里查找 file1 的第 5000 个字节所在的簇号，最后访问磁盘中的该簇。因此，需要访问目录文件 dir1 所在的 48 号簇，（1 分）及文件 file1 的 106 号簇。（1 分）</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：位图法</span>
</div>
<div class="exam-stem"><p>文件系统用 位图法 表示磁盘空间的分配情况，位图存于磁盘的 32～127 号块中，每个盘块占 1024 个字节，盘块和块内字节均从 0 开始编号。假设要释放的盘块号为 409612，则位图中要修改的位所在的盘块号和块内字节序号分别是（ ）。</p>
<p>A. 81、1</p>
<p>B. 81、2</p>
<p>C. 82、1</p>
<p>D. 82、2</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>盘块号＝起始块号 + ⌊盘块号/(1024x8)」= 32 + ⌊409612/(1024x8)」= 32 + 50 = 82，这里问的是块内字节号而不是位号，因此还需要除以 8（1 字节=8 位），块内字节号= ⌊（盘块号%(1024x8))/8」= 1。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：文件物理结构</span>
</div>
<div class="exam-stem"><p>文件 F 由 200 条记录组成，记录从 1 开始编号。用户打开文件后，欲将内存中的一条记录插入文件 F 中，作为其第 30 条记录。请回答下列问题，并说明理由。</p>
<p>(1) 若文件系统采用连续分配方式，每个磁盘块存放一条记录，文件 F 存储区域前后均有足够的空闲磁盘空间，则完成上述插入操作最少需要访问多少次磁盘块？F 的文件控制块内容会发生哪些改变？</p>
<p>(2) 若文件系统采用链接分配方式，每个磁盘块存放一条记录和一个链接指针，则完成上述插入操作需要访问多少次磁盘块？若每个存储块大小为 1KB，其中 4B 存放链接指针，则该文件系统支持的文件最大长度是多少？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）系统采用顺序分配方式时，插入记录需要移动其他的记录块，整个文件共有 200 条记录，要插入新记录作为第 30 条，而存储区前后均有足够的磁盘空间，且要求最少的访问存储块数，则要把文件前 29 条记录前移，若算访盘次数移动一条记录读出和存回磁盘各是一次访盘，29 条记录共访盘 58 次，存回第 30 条记录访盘 1 次，共访盘 59 次。（1 分）</p>
<p>F 的文件控制区的起始块号和文件长度的内容会因此改变。（1 分）</p>
<p>2）文件系统采用链接分配方式时，插入记录并不用移动其他记录，只需找到相应的记录，修改指针即可。插入的记录为其第 30 条记录，那么 需要找到文件系统的第 29 块，一共需要访盘 29 次，然后把第 29 块的下块地址部分赋给新块，把新块存回内存会访盘 1 次，然后修改内存中第 29 块的下块地址字段，再存回磁盘（1 分），一共访盘 31 次。（1 分）</p>
<p>4 字节共 32 位，可以寻址 232=4G 块存储块，每块的大小为 1KB，即 1024B，其中下块地址部分占 4B，数据部分占 1020B，那么该系统的文件最大长度是 4G×1020B=4080GB。（2 分）</p>
<p>【评分说明】</p>
<p>①第 1 小题的第 2 小问，若答案中不包含文件的起始地址和文件大小，则不给分。</p>
<p>②若按 1024×232B=4096GB 计算最大长度，给 1 分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：外存空间管理、位图法</span>
</div>
<div class="exam-stem"><p>现有一个容量为 10GB 的磁盘分区，磁盘空间以簇 (Cluster) 为单位进行分配，簇的大小为 4KB，若采用位图法管理该分区的空闲空间，即用一位 (bit) 标识一个簇是否被分配，则存放该位图所需簇的个数为（ ）。</p>
<p>A. 80</p>
<p>B. 320</p>
<p>C. 80K</p>
<p>D. 320K</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>簇 的总数为 10GB/4KB = 2.5M, 用一位标识一簇是否被分配，则整个磁盘共需要 2.5M 位，即需要 2.5M/8 =320KB, 因此共需要 320KB/4KB = 80 个簇，选 A。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：inode</span>
</div>
<div class="exam-stem"><p>若某文件系统索引结点 (inode) 中有直接地址项和间接地址项，则下列选项中，与单个文件长度无关的因素是（ ）。</p>
<p>A. 索引结点的总数</p>
<p>B. 间接地址索引的级数</p>
<p>C. 地址项的个数</p>
<p>D. 文件块大小</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>四个选项中，只有 A 选项是与单个文件长度无关的。索引结点 的总数即文件的总数，与单个文件的长度无关；间接地址级数越多、地址项数越多、文件块越大，单个文件的长度就会越大。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：文件系统-索引结构、FCB、最大文件长度</span>
</div>
<div class="exam-stem"><p>某文件系统空间的最大容量为 4TB（1TB= 2^40 B）（补全），以磁盘块为基本分配单位。磁盘块大小为 1KB。文件控制块 (FCB) 包含一个 512B 的索引表区。请回答下列问题。</p>
<p>(1) 假设索引表区仅采用直接索引结构，索引表区存放文件占用的磁盘块号，索引表项中块号最少占多少字节？可支持的单个文件最大长度是多少字节？</p>
<p>(2) 假设索引表区采用如下结构：第 0～7 字节采用 &lt;起始块号，块数&gt; 格式表示文件创建时预分配的连续存储空间，其中起始块号占 6B，块数占 2B；剩余 504 字节采用直接索引结构，一个索引项占 6B，那么可支持的单个文件最大长度是多少字节？为了使单个文件的长度达到最大，请指出起始块号和块数分别所占字节数的合理值并说明理由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 4TB / 1KB = 2^40 / 2^10 = 2^30 块，块号需 30 位，最少占 4 字节（⌈30/8⌉=4）。索引表区 512B，可容纳 512/4 = 128 个直接索引项，故单个文件最大长度 = 128 × 1KB = 128KB。</p>
<p>(2) 起始块号占 6B、块数占 2B 时：连续存储空间最多可表示 2^16 - 1 = 65535 块；剩余 504B 采用直接索引，一个索引项 6B，共 504/6 = 84 项，可索引 84 块。故单个文件最大长度 = (65535 + 84) × 1KB = 64MB + 84KB（即 65619KB）。</p>
<p>为使单个文件长度达到最大，应让连续区的块数字段表示的空间尽可能接近系统最大容量 4TB。合理值为起始块号占 4B、块数占 4B：起始块号 4B 可寻址 2^32 个磁盘块，即覆盖整个 4TB 文件系统空间；块数 4B 也可表示最多 2^32 个磁盘块（4TB），从而使文件长度达到上限。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页面置换-驻留集扫描回收策略</span>
</div>
<div class="exam-stem"><p>某请求分页系统的局部页面置换策略如下：系统从 0 时刻开始扫描，每隔 5 个时间单位扫描一轮驻留集（扫描时间忽略不计），本轮没有被访问过的页框将被系统回收，并放入到空闲页框链尾，其中内容在下一次被分配之前不被清空。当发生缺页时，如果该页曾被使用过且还在空闲页框链表中，则重新放回进程的驻留集中；否则，从空闲页框链表头部取出一个页框。</p>
<p>假设不考虑其他进程的影响和系统开销，初始时进程驻留集为空。目前系统空闲页框链表中页框号依次为 32、15、21、41。进程 P 依次访问的 &lt;虚拟页号，访问时刻&gt; 是：</p>
<p>&lt;1, 1&gt;、&lt;3, 2&gt;、&lt;0, 4&gt;、&lt;0, 6&gt;、&lt;1, 11&gt;、&lt;0, 13&gt;、&lt;2, 14&gt;。请回答下列问题。</p>
<p>(1) 访问&lt;0, 4&gt;时，对应的页框号是什么？</p>
<p>(2) 访问&lt;1, 11&gt;时，对应的页框号是什么？说明理由。</p>
<p>(3) 访问&lt;2, 14&gt;时，对应的页框号是什么？说明理由。</p>
<p>(4) 该策略是否适合于时间局部性好的程序？说明理由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 21。访问 &lt;1,1&gt; 分配空闲链头页框 32，访问 &lt;3,2&gt; 分配页框 15，访问 &lt;0,4&gt; 分配页框 21。</p>
<p>(2) 32。时刻 5 扫描时 32、15、21 均被访问过，不回收；时刻 10 扫描时只有 21 在上一轮被访问，32、15 被回收并放入空闲链尾（空闲链变为 41→32→15），驻留集只剩 21。访问 &lt;1,11&gt; 时 1 号页曾被访问且页框 32 还在空闲链中（内容未清空），故将页框 32 重新放回驻留集。</p>
<p>(3) 41。访问 &lt;2,14&gt; 时发生缺页，2 号页不在空闲链中，从空闲链头部取出页框 41。</p>
<p>(4) 适合。该策略会保留最近访问过的页面，对时间局部性好的程序，刚被回收的页面更可能再次被访问，可从空闲页框链表中重新取回，减少缺页，优势更明显。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：文件系统-物理结构（连续/链式/索引）、FCB 存储方式</span>
</div>
<div class="exam-stem"><p>某文件系统为一级目录结构，文件的数据一次性写入磁盘，已写入的文件不可修改，但可多次创建新文件。请回答如下问题∶</p>
<p>(1) 在连续、链式、索引三种（补全）文件的数据块组织方式中。哪种更合适？要求说明理由。为定位文件数据块，需要在 FCB 中设计哪些相关描述字段？</p>
<p>(2) 为快速找到文件，对于 FCB，是集中存储好，还是与对应的文件数据块连续存储好？要求说明理由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 连续结构更合适。因为文件一次性写入、不可修改，不存在插入问题，连续结构可满足一次性写入磁盘，且减少了其他不必要的空间开销，顺序查找读取速度最快、支持随机访问。FCB 中需设计文件数据块的起始块号和文件长度（块数）等字段。</p>
<p>(2) FCB 集中存储好。目录存放在磁盘上，检索目录需访问磁盘，速度较慢；集中存储将文件控制块集中存放，可减少目录所占磁盘块数，从而减少检索目录时的磁盘 I/O 次数和磁头移动次数，加快文件检索速度。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：进程同步与互斥-信号量（生产者-消费者变型）</span>
</div>
<div class="exam-stem"><p>某银行提供 1 个服务窗口和 10 个顾客等待座位。顾客到达银行时，若有空座位，则到取号机领取一个号，等待叫号。取号机每次仅允许一位顾客使用。当营业员空闲时，通过叫号选取一位顾客，并为其服务。顾客和营业员的活动过程描述如下：</p>
<p><code>`</code>c</p>
<p>cobegin</p>
<p>{</p>
<p>    process 顾客 i</p>
<p>    {</p>
<p>        从取号机获得一个号码;</p>
<p>        等待叫号;</p>
<p>        获得服务;</p>
<p>    }</p>
<p>    process 营业员</p>
<p>    {</p>
<p>        while (TRUE) {</p>
<p>            叫号;</p>
<p>            为顾客服务;</p>
<p>        }</p>
<p>    }</p>
<p>}coend</p>
<p><code>`</code></p>
<p>请添加必要的信号量和 P、V（或 <code>wait()</code>、<code>signal()</code>）操作实现上述过程的互斥和同步。要求写出完整的过程，说明信号量的含义并赋初值。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>定义信号量：</p>
<p>- <code>seets = 10</code>：空座位数（资源信号量）</p>
<p>- <code>mutex = 1</code>：取号机互斥信号量</p>
<p>- <code>haveCustom = 0</code>：顾客与营业员同步，无顾客时营业员休息</p>
<p><code>`</code>c</p>
<p>semaphore seets = 10;      // 有 10 个座位的资源信号量</p>
<p>semaphore mutex = 1;       // 取号机互斥信号量</p>
<p>semaphore haveCustom = 0;  // 顾客与营业员同步，无顾客时营业员休息</p>
<p>process 顾客 {</p>
<p>    P(seets);                 // 等空位</p>
<p>    P(mutex);                 // 申请使用取号机</p>
<p>    从取号机上取号;</p>
<p>    V(mutex);                 // 取号完毕</p>
<p>    V(haveCustom);            // 通知营业员有新顾客到来</p>
<p>    等待营业员叫号;</p>
<p>    V(seets);                 // 离开座位接受服务</p>
<p>}</p>
<p>process 营业员 {</p>
<p>    while (TRUE) {</p>
<p>        P(haveCustom);        // 没有顾客则休息</p>
<p>        叫号;</p>
<p>        为顾客服务;</p>
<p>    }</p>
<p>}</p>
<p><code>`</code></p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：磁盘调度-CSCAN、磁盘空闲空间管理（位示图）、Flash 存储器</span>
</div>
<div class="exam-stem"><p>假设计算机系统采用 CSCAN（循环扫描）磁盘调度策略，使用 2KB 的内存空间记录 16384 个磁盘块的空闲状态。</p>
<p>(1) 请说明在上述条件如何进行磁盘块空闲状态的管理。</p>
<p>(2) 设某单面磁盘的旋转速度为 6000rpm，每个磁道有 100 个扇区，相邻磁道间的平均移动的时间为 1ms。若在某时刻，磁头位于 100 号磁道处，并沿着磁道号增大的方向移动（见下图），磁道号的请求队列为 50, 90, 30, 120，对请求队列中的每个磁道需读取 1 个随机分布的扇区，则读完这个扇区点共需要多少时间？需要给出计算过程。</p>
<p>(3) 如果将磁盘替换为随机访问的 Flash 半导体存储器（如 U 盘、SSD 等），是否有比 CSCAN 更高效的磁盘调度策略？若有，给出磁盘调度策略的名称并说明理由；若无，说明理由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 采用位示图（位图）管理。2KB = 16384 bit，用 16384 个二进制位对应 16384 个磁盘块，每位取 0/1 表示对应磁盘块空闲/占用。</p>
<p>(2) CSCAN 单向扫描：磁头从 100 号磁道沿增大方向移动，先访问 120，然后回到 0 号磁道方向依次访问 30、50、90（原题配图所示）。移动磁道数 = (120-100) + (120-30) + (50-30) + (90-50) = 20+90+20+40 = 170，寻道时间 = 170×1ms = 170ms。磁盘转速 6000rpm = 100 转/秒，每转 10ms，平均旋转延迟 = 5ms，4 个扇区共 20ms。每磁道 100 个扇区，读取一个扇区的时间 = 10ms/100 = 0.1ms，4 个扇区共 0.4ms。总时间 = 170 + 20 + 0.4 = 190.4ms。</p>
<p>(3) 有，采用 FCFS（先来先服务）策略。Flash 半导体存储器采用随机访问，不存在磁盘的寻道时间和旋转延迟，按 I/O 请求先后顺序服务即可，无需使用 CSCAN 等磁盘调度算法。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件系统-当前工作目录</span>
</div>
<div class="exam-stem"><p>设置当前工作目录的的主要目的是（）。</p>
<p>A. 节省外存空间</p>
<p>B. 节省内存空间</p>
<p>C. 加快文件的检索速度</p>
<p>D. 加快文件的读/写速度</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>当一个文件系统含有多级目录时，每访问一个文件，都要使用从树根开始到树叶为止、包括各中间结点名的全路径名。当前目录又称工作目录，进程对各个文件的访问都相对于当前目录进行，而不需要从根目录一层一层的检索，加快了文件的检索速度。选项 A 和 B 都与相对目录无关；选项 D，文件的读/写速度取决于磁盘的性能。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件系统-混合索引结构</span>
</div>
<div class="exam-stem"><p>设文件索引结点中有 7 个地址项，其中 4 个地址项是直接地址索引，2 个地址项是一级间接地址索引，1 个地址项是二级间接地址索引，每个地址项大小为 4B，若磁盘索引块和磁盘数据块大小均为 256B，则可表示的单个文件最大长度是（）。</p>
<p>A. 33KB</p>
<p>B. 519KB</p>
<p>C. 1057KB</p>
<p>D. 1651KB</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>每个磁盘索引块和磁盘数据块大小均为 256B，每个磁盘索引块有 256/4=64 个地址项。因此，4 个直接地址索引指向的数据块大小为 4×256B；2 个一级间接索引包含的直接地址索引数为 2×(256/4)，即其指向的数据块大小为 2×(256/4)×256B。1 个二级间接索引所包含的直接地址索引数为 (256/4)×(256/4)，即其所指向的数据块大小为 (256/4)×(256/4)×256B。即 7 个地址项所指向的数据块总大小为 4×256+2×(256/4)×256+(256/4)×(256/4)×256=1082368B=1057KB。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：内存管理-动态分区最佳适配</span>
</div>
<div class="exam-stem"><p>某基于动态分区存储管理的计算机，其主存容量为 55MB（初始为空闲），采用最佳适配 (Best Fit) 算法，分配和释放的顺序为：分配 15MB、分配 30MB、释放 15MB、分配 8MB、分配 6MB（补全），此时主存中最大空闲分区的大小是（）。</p>
<p>A. 7MB</p>
<p>B. 9MB</p>
<p>C. 10MB</p>
<p>D. 15MB</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>最佳适应算法是指每次为作业分配内存空间时，总是找到能满足空间大小需要的最小的空闲分区给作业，可以产生最小的内存空闲分区，如下图所示。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件系统-软链接与硬链接（引用计数）</span>
</div>
<div class="exam-stem"><p>设文件 F1 的当前引用计数值为 1，先建立 F1 的符号链接（软链接）文件 F2，再建立 F1 的硬链接文件 F3，然后删除 F1。此时，F2 和 F3 的引用计数值分别是（）。</p>
<p>A. 0、1</p>
<p>B. 1、1</p>
<p>C. 1、2</p>
<p>D. 2、1</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>符号链接是一个单独的文件，创建时它的引用计数值为 1；建立硬链接时，源文件引用计数值加 1。删除文件时，删除操作对于符号链接是不可见的，这并不影响文件系统，当以后再通过符号链接访问时，发现文件不存在，直接删除符号链接；但对于硬链接则不可以直接删除，引用计数值减 1，若值不为 0，则不能删除此文件，因为还有其他硬链接指向此文件。</p>
<p>当建立 F2 时，F1 和 F2 的引用计数值都为 1。当再建立 F3 时，F1 和 F3 的引用计数值就都变成了 2。当后来删除 F1 时，F3 的引用计数值为 2-1 = 1，F2 的引用计数值一直不变。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件系统-FCB（存取控制信息）</span>
</div>
<div class="exam-stem"><p>文件系统中，文件访问控制信息存储的合理位置是（）。</p>
<p>A. 文件控制块</p>
<p>B. 文件分配表</p>
<p>C. 用户口令表</p>
<p>D. 系统注册表</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>为了实现"按名存取"，在文件系统中为每个文件设置用于描述和控制文件的数据结构，称之为文件控制块 (FCB)。在文件控制块中，通常包含以下三类信息，即基本信息、存取控制信息及使用信息。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件系统-物理结构（索引结构）</span>
</div>
<div class="exam-stem"><p>下列文件物理结构中，适合随机访问且易于文件扩展的是（）。</p>
<p>A. 连续结构</p>
<p>B. 索引结构</p>
<p>C. 链式结构且磁盘块定长</p>
<p>D. 链式结构且磁盘块变长</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>文件的物理结构包括连续、链式、索引三种，其中链式结构不能实现随机访问，连续结构的文件不易于扩展。因此随机访问且易于扩展是索引结构的特性。</p></div></div></details>
</div>
</div>"""

BODIES["ch5-1"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 31 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：设备分配和回收</span>
</div>
<div class="exam-stem"><p>对于具备设备独立性的系统，下列叙述中，错误的是（ ）。</p>
<p>A. 可以使用文件名访问物理设备</p>
<p>B. 用户程序使用逻辑设备名访问物理设备</p>
<p>C. 需要建立逻辑设备与物理设备之间的映射关系</p>
<p>D. 更换物理设备后必须修改访问该设备的应用程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>设备可视为特殊文件，选项 A 正确。用户使用 逻辑设备名 来访问物理文件，有利于设备独 立性，选项 B 正确。通过逻辑设备名访问物理设备时，需要建立逻辑设备和物理设备之间 的 映射关系，选项 C 正确。应用程序按逻辑设备名访问设备，再经驱动程序的处理来控制物理设备，若更换物理设备，则只需更换驱动程序，而无须修改应用程序，选项 D 错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：中断IO</span>
</div>
<div class="exam-stem"><p>下列与中断相关的操作中，由操作系统完成的是（）。</p>
<p>Ⅰ、保存被中断程序的中断点</p>
<p>Ⅱ、提供中断服务</p>
<p>Ⅲ、初始化中断向量表</p>
<p>Ⅳ、保存中断屏蔽字</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅰ、Ⅱ、Ⅳ</p>
<p>C. 仅Ⅲ、Ⅳ</p>
<p>D. 仅Ⅱ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>当 CPU 检测到中断信号后，由硬件自动保存被中断程序的断点（即程序计数器 PC）, I 错 误。之后，硬件找到该中断信号对应的中断向量，中断向量指明中断服务程序入口地址（各 中断向量统一存放在中断向量表中，该表由操作系统初始化，Ⅲ 正确）。接下来开始执行 中断服务程序，保存 PSW、保存中断屏蔽字、保存各通用寄存器的值，并提供与中断信号 对应的中断服务，中断服务程序属于操作系统内核，Ⅱ 和 Ⅳ 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：中断IO</span>
</div>
<div class="exam-stem"><p>定时器产生时钟中断后，由时钟中断服务程序更新的部分内容是（  ）。</p>
<p>Ⅰ.内核中时钟变量的值</p>
<p>Ⅱ.当前进程占用 CPU 的时间</p>
<p>Ⅲ.当前进程在时间片内的剩余执行时间</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅱ、Ⅲ</p>
<p>C. 仅Ⅰ、Ⅲ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>时钟中断的主要工作是处理和时间有关的信息以及决定是否执行调度程序，和时间有关的所有信息，包括系统时间、进程的时间片、延时、使用 CPU 的时间、各种定时器，故 Ⅰ、Ⅱ、Ⅲ 均正确，选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：页表、地址翻译、中断IO</span>
</div>
<div class="exam-stem"><p>假定题 44 给出的计算机 M 采用二级分页虚拟存储管理方式，虚拟地址格式如下：</p>
<p>| 页目录号（10 位） | 页表索引（10 位） | 页内偏移量（12 位） |</p>
<p>请针对题 43 的函数 f1 和题 44 中的机器指令代码，回答下列问题。</p>
<p>(1) 函数 f1 的机器指令代码占多少页？</p>
<p>(2) 取第 1 条指令（push ebp）时，若在进行地址变换的过程中需要访问内存中的页目录和页表，则会分别访问它们各自的第几个表项（编号从 0 开始）？</p>
<p>(3) M 的 I/O 采用中断控制方式。若进程 P 在调用 f1 之前通过 scanf() 获取 n 的值，则在执行 scanf() 的过程中，进程 P 的状态会如何变化？CPU 是否会进入内核态？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）函数 1 的代码段中所有指令的虚拟地址的高 20 位相同，因此 1 的机器指令代码在同 一页中，仅占用 1 页。（1 分）页目录号用于寻找页目录的表项，该表项包含页表的位置。页表 索引用于寻找页表的表项，该表项包含页的位置。</p>
<p>2）push ebp 指令的虚拟地址的最高 10 位（页目录号）为 0000000001，中间 10 位（页 表索引）为 0000000001，所以，取该指令时访问了页目录的第 1 个表项，（1 分）在对应的页 表中访问了第 1 个表项。（1 分）</p>
<p>3）在执行 scanf0 的过程中，进程 P 因等待输入而从执行态变为阻塞态。（1 分）输入结束 时，P 被中断处理程序唤醒，变为就绪态。（1 分）P 被调度程序调度，变为运行态。（1 分）CPU 状态会从用户态变为内核态。（1 分）</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：DMA</span>
</div>
<div class="exam-stem"><p>系统将数据从磁盘读到内存的过程包括以下操作：</p>
<p>① DMA 控制器发出中断请求</p>
<p>② 初始化 DMA 控制器并启动磁盘</p>
<p>③ 从磁盘传输一块数据到内存缓冲区</p>
<p>④ 执行“DMA 结束”中断服务程序</p>
<p>正确的执行顺序是（ ）。</p>
<p>A. ③→①→②→④</p>
<p>B. ②→③→①→④</p>
<p>C. ②→①→③→④</p>
<p>D. ①→②→④→③</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在开始 DMA 传输时，主机向内存写入 DMA 命令块，向 DMA 控制器写入该命令块的地址，启动 I/O 设备。然后，CPU 继续其他工作，DMA 控制器则继续下去直接操作内存总线，将地址放到总线上开始传输。当整个传输完成后，DMA 控制器中断 CPU。因此执行顺序是 ②→③→①→④ 选 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：操作系统概念</span>
</div>
<div class="exam-stem"><p>与单道程序系统相比，多道程序系统的优点是（  ）</p>
<p>Ⅰ.CPU 利用率高</p>
<p>Ⅱ.系统开销小</p>
<p>Ⅲ.系统吞吐量大</p>
<p>Ⅳ.I/O 设备利用率高</p>
<p>A. 仅Ⅰ、Ⅲ</p>
<p>B. 仅Ⅰ、Ⅳ</p>
<p>C. 仅Ⅱ 、Ⅲ</p>
<p>D. 仅Ⅰ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>多道程序系统通过组织作业（编码或数据）使 CPU 总有一个作业可执行，从而提高了 CPU 的利用率、系统吞吐量和 I/O 设备利用率，I、III、IV 是优点。但系统要付出额外的开销来组织作业和切换作业，II 错误。所以选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度算法、时间片轮转</span>
</div>
<div class="exam-stem"><p>下列有关基于时间片的进程调度的叙述中，错误的是（ ）。</p>
<p>A. 时间片越短，进程切换的次数越多，系统开销也越大</p>
<p>B. 当前进程的时间片用完后，该进程状态由执行态变为阻塞态</p>
<p>C. 时钟中断发生后，系统会修改当前进程在时间片内的剩余时间</p>
<p>D. 影响时间片大小的主要因素包括响应时间、系统开销和进程数量等</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>进程切换带来系统开销，切换次数越多，开销越大，A 正确。当前进程的时间片用完后，它的状态由执行态变为就绪态，B 错误。时钟中断是系统中特定的周期性时钟节拍。操作系统通过它来确定时间间隔，实现时间的延时和任务的超时，C 正确。现代操作系统为了保证性能最优，通常根据响应时间、系统开销、进程数量、进程运行时间、进程切换开销等因素确定 时间片大小，D 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：SPOOLing</span>
</div>
<div class="exam-stem"><p>下列关于 SPOOLing 技术的叙述中，错误的是（ ）。</p>
<p>A. 需要外存的支持</p>
<p>B. 需要多道程序设计技术的支持</p>
<p>C. 可以让多个作业共享一台独占设备</p>
<p>D. 由用户作业控制设备与输入/输出井之间的数据传送</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>SPOOLing 是利用专门的外围控制机，将低速 I/O 设备上的数据传送到高速磁盘上，或者相反。SPOOLing 的意思是外部设备同时联机操作，又称为假脱机输入／输出操作，是操作系统中采用的一项将独占设备改造成共享设备的技术。高速磁盘即外存，A 正确。SPOOLing 技术需要进行输入/输出操作，单道批处理系统无法满足，B 正确。SPOOLing 技术实现了将独占设备改造成共享设备的技术，C 正确。设备与输入／输出井之间数据的传送是由系统实现的，D 错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：硬件互斥指令</span>
</div>
<div class="exam-stem"><p>使用 TSL (Test and Set Lock) 指令实现进程互斥的伪代码如下所示。</p>
<p><code>`</code></p>
<p>do {</p>
<p>    ...</p>
<p>    while (TSL(&amp;lock));</p>
<p>    critical section;</p>
<p>    lock = FALSE;</p>
<p>    ...</p>
<p>} while (TRUE);</p>
<p><code>`</code></p>
<p>下列与该实现机制相关的叙述中，正确的是（ ）。</p>
<p>A. 退出临界区的进程负责唤醒阻塞态进程</p>
<p>B. 等待进入临界区的进程不会主动放弃 CPU</p>
<p>C. 上述伪代码满足“让权等待”的同步准则</p>
<p>D. while (TSL(&amp;lock)) 应在关中断状态下执行</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 硬件互斥，当进程退出临界区时置 lock 为 FALSE，会负责唤醒处于就绪状态的进程，A 错误。若等待进入临界区的进程会一直停留在执行 while(TSL(&amp;lock)) 的循环中，不会主动放弃 CPU, B 正确。让权等待，即当进程不能进入临界区时，应立即释放处理器，防止进程忙等待。通过 B 选项的分析中发现上述伪代码并不满足“让权等待”的同步准则，C 错误。若 while(TSL(&amp;lock)) 在关中断状态下执行，当 TSL(&amp;lock) 一直为 true 时，不再开中断，则系统可能会因此终止，D 错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：处理机调度概念</span>
</div>
<div class="exam-stem"><p>某单 CPU 系统中有输入和输出设备各 1 台，现有 3 个并发执行的作业，每个作业的输入、计算和输出时间均分别为 2ms，3ms 和 4ms，且都按输入、计算和输出的顺序执行，则执行完 3 个作业需要的时间最少是（）。</p>
<p>A. 15ms</p>
<p>B. 17ms</p>
<p>C. 22ms</p>
<p>D. 27ms</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>这类调度题目最好画图。因 CPU、输入设备、输出设备都只有一个，因此各操作步骤不能重叠，画出运行时的甘特图后就能清楚地看到不同作业间的时序关系，如下表所示。</p>
<p>[图表] 作业\时间 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 1 2 3 输入 计算 输出 17 输入 计算 输出 输入 计算 输出</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：操作系统概念</span>
</div>
<div class="exam-stem"><p>下列关于批处理系统的叙述中，正确的是（  ）</p>
<p>Ⅰ.批处理系统允许多个用户与计算机直接交互</p>
<p>Ⅱ.批处理系统分为单道批处理系统和多道批处理系统</p>
<p>Ⅲ.中断技术使得多道批处理系统的 I/O 设备可与 CPU 并行工作</p>
<p>A. 仅Ⅱ、Ⅲ</p>
<p>B. 仅Ⅱ</p>
<p>C. 仅Ⅰ、Ⅱ</p>
<p>D. 仅Ⅰ、Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察操作系统 发展历程。批处理系统中，作业执行时用户无法干预其运行，只能通过事先配置作业控制来间接干预，缺少交互能力，也因此才发展出分时系统，I 错误。批处理系统按发展历程又分为单道批处理系统、多道批处理系统，II 正确。多道程序设计技术允许同时把多个程序放入内存，并允许它们交替在 CPU 中运行，它们共享系统中的各种硬、软件资源，当 一道程序因 I/O 请求而暂停运行时，CPU 便立即转去运行另 一道程序，即多道批处理系统的 I/O 设备可与 CPU 并行工作，这都是借助于中断技术实现的，III 正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：缓冲区</span>
</div>
<div class="exam-stem"><p>在系统内存中设置磁盘缓冲区的主要目的是（ ）。</p>
<p>A. 减少磁盘 I/O 次数</p>
<p>B. 减少平均寻道时间</p>
<p>C. 提高磁盘数据可靠性</p>
<p>D. 实现设备无关性</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>磁盘和内存的速度差异，决定了可以将内存经常访问的文件调入磁盘缓冲区，从高速缓存中复制的访问比磁盘 I/O 的机械操作要快很多。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程状态</span>
</div>
<div class="exam-stem"><p>下列选项中，会导致进程从执行态变为就绪态的事件是（  ）。</p>
<p>A. 执行 P(wait) 操作</p>
<p>B. 申请内存失败</p>
<p>C. 启动 I/O 设备</p>
<p>D. 被高优先级进程抢占</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>参考 状态转化，A、B 和 C 都 因为请求某一资源会进入阻塞态，而 D 只是被剥夺了处理机资源，进入就绪态，一 旦得到处理机即可运行。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：用户态和内核态</span>
</div>
<div class="exam-stem"><p>假定下列指令已装入指令寄存器，则执行时不可能导致 CPU 从用户态变为内核态（系统态）的是（ ）。</p>
<p>A. DIV R0, R1; (R0)/(R1)→R0</p>
<p>B. INT n; 产生软中断</p>
<p>C. NOT R0; 寄存器 R0 的内容取非</p>
<p>D. MOV R0, addr; 把地址 addr 的内存数据放入寄存器 R0 中</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>考虑到部分指令可能出现异常（导致中断），从而转到 内核模式。指令 A 有除零异常的可能，指令 B 为中断指令，指令 D 有缺页异常的可能，指令 C 不会发生异常。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：寄存器类型、中断IO</span>
</div>
<div class="exam-stem"><p>处理外部中断时，应该由操作系统保存的是（ ）。</p>
<p>A. 程序计数器（PC）的内容</p>
<p>B. 通用寄存器的内容</p>
<p>C. 块表（TLB）中的内容</p>
<p>D. Cache 中的内容</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在 中断处理流程 中，PC 值由中断隐指令自动保存，而通用寄存器 内容由操作系统保存。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：页表</span>
</div>
<div class="exam-stem"><p>下列选项中，属于多级页表优点的是（ ）。</p>
<p>A. 加快地址变换速度</p>
<p>B. 减少缺页中断次数</p>
<p>C. 减少页表项所占字节数</p>
<p>D. 减少页表所占的连续内存空间</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>多级页表 不仅不会加快地址的变换速度，而且会因为增加更多的查表过程，使地址转换速度减慢；也不会减少缺页中断的次数，反而如果访问过程中多级的页表都不在内存中，会大大增加缺页的次数，也并不会减少页表项所占的字节数，而多级页表能够减少页表所占的连续内存空间，即当页表太大时，将页表再分级，可以把每张页表控制在一页之内，减少页表所占的连续内存空间，因此选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：用户态和内核态、陷阱指令</span>
</div>
<div class="exam-stem"><p>下列指令中，不能在用户态执行的是（ ）。</p>
<p>A. trap 指令</p>
<p>B. 跳转指令</p>
<p>C. 压栈指令</p>
<p>D. 关中断指令</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>trap 指令、跳转指令和压栈指令均可以在用户态执行，其中 trap 指令负责由用户态转换成为内核态，而关中断指令为特权指令，必须在核心态才能执行，选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：死锁产生的必要条件</span>
</div>
<div class="exam-stem"><p>某系统有 n 台互斥使用的同类设备，三个并发进程分别需要 3、4、5 台设备，可确保系统不发生死锁的设备数 n 最小为（ ）。</p>
<p>A. 9</p>
<p>B. 10</p>
<p>C. 11</p>
<p>D. 12</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 死锁产生的必要条件，三个并发进程分别需要 3、4、5 台设备，当系统只有 (3-1) + (4-1) + (5-1) =9 台设备时，第一个进程分配 2 台，第二个进程分配 3 台，第三个进程分配 4 台。这种情况下，三个进程均无法继续执行下去，发生死锁。当系统中再增加 1 台设备，也就是总共 10 台设备时，这最后 1 台设备分配给任意一个进程都可以顺利执行完成，因此保证系统不发生死锁的最小设备数为 10。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：CHS地址、IO软件层次</span>
</div>
<div class="exam-stem"><p>用户程序发出磁盘 I/O 请求后，系统的处理流程是：用户程序→系统调用处理程序→设备驱动程序→中断处理程序。其中，计算数据所在磁盘的柱面号、磁头号、扇区号的程序是（ ）。</p>
<p>A. 用户程序</p>
<p>B. 系统调用处理程序</p>
<p>C. 设备驱动程序</p>
<p>D. 中断处理程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>计算磁盘号、磁头号和扇区号的工作是由 设备驱动程序 完成的。题中的功能因设备硬件的不同而不同，因此应由厂家提供的设备驱动程序实现。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：磁盘 I/O 性能-改善措施</span>
</div>
<div class="exam-stem"><p>下列选项中，不能改善磁盘设备 I/O 性能的是（）。</p>
<p>A. 重排 I/O 请求次序</p>
<p>B. 在一个磁盘上设置多个分区</p>
<p>C. 预读和滞后写</p>
<p>D. 优化文件物理块的分布</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>对于 A，重排 I/O 请求次序也就是进行 I/O 调度，从而使进程之间公平地共享磁盘访问，减少 I/O 完成所需要的平均等待时间。对于 C，缓冲区结合预读和滞后写技术对于具有重复性及阵发性的 I/O 进程改善磁盘 I/O 性能很有帮助。对于 D，优化文件物理块的分布可以减少寻找时间与延迟时间，从而提高磁盘性能。在一个磁盘上设置多个分区与改善设备 I/O 性能并无多大联系，相反还会带来处理的复杂和降低利用率。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：I/O 软件层次</span>
</div>
<div class="exam-stem"><p>操作系统的 I/O 子系统通常由四个层次组成，每一层明确定义了与邻近层次的接口。其合理的层次组织排列顺序是（）。</p>
<p>A. 用户级 I/O 软件、设备无关软件、设备驱动程序、中断处理程序</p>
<p>B. 用户级 I/O 软件、设备无关软件、中断处理程序、设备驱动程序</p>
<p>C. 用户级 I/O 软件、设备驱动程序、设备无关软件、中断处理程序</p>
<p>D. 用户级 I/O 软件、中断处理程序、设备无关软件、中断处理程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>设备管理软件一般分为以下层次：用户层、与设备无关的系统调用处理层、设备驱动程序以及中断处理程序。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：中断处理-程序状态字寄存器保护</span>
</div>
<div class="exam-stem"><p>中断处理和子程序调用都需要压栈以保护现场，中断处理一定会保存而子程序调用不需要保存其内容的是（）。</p>
<p>A. 程序计数器</p>
<p>B. 程序状态字寄存器</p>
<p>C. 通用数据寄存器</p>
<p>D. 通用地址寄存器</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>子程序调用只需保存程序断点，即该指令的下一条指令的地址；中断调用子程序不仅要保护断点（PC 的内容），而且要保护程序状态字寄存器的内容 PSW。在中断处理中，最重要的两个寄存器是 PC 和 PSWR。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：用户态与内核态-"发生"与"执行"的区别</span>
</div>
<div class="exam-stem"><p>下列选项中，不可能在用户态发生的事件是（）。</p>
<p>A. 系统调用</p>
<p>B. 外部中断</p>
<p>C. 进程切换</p>
<p>D. 缺页</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题关键是对"在用户态发生"（与上题的"执行"区分）的理解。</p>
<p>对于 A，系统调用是操作系统提供给用户程序的接口，系统调用发生在用户态，被调用程序在核心态下执行。</p>
<p>对于 B，外部中断是用户态到核心态的"门"，也发生在用户态，在核心态完成中断过程。</p>
<p>对于 C，进程切换属于系统调用执行过程中的事件，只能发生在核心态。</p>
<p>对于 D，缺页产生后，在用户态发生缺页中断，然后进入核心态执行缺页中断服务程序。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：I/O 软件层次-磁盘 I/O 处理流程</span>
</div>
<div class="exam-stem"><p>用户程序发出磁盘 I/O 请求后，系统的正确处理流程是（）。</p>
<p>A. 用户程序→系统调用处理程序→中断处理程序→设备驱动程序</p>
<p>B. 用户程序→系统调用处理程序→设备驱动程序→中断处理程序</p>
<p>C. 用户程序→设备驱动程序→系统调用处理程序→中断处理程序</p>
<p>D. 用户程序→设备驱动程序→中断处理程序→系统调用处理程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>I/O 软件一般从上到下分为四个层次：用户层、与设备无关的软件层、设备驱动程序以及中断处理程序。与设备无关的软件层也就是系统调用的处理程序。</p>
<p>当用户使用设备时，首先在用户程序中发起一次系统调用，操作系统的内核接到该调用请求后请求调用处理程序进行处理，再转到相应的设备驱动程序，当设备准备好或所需数据到达后设备硬件发出中断，将数据按上述调用顺序逆向回传到用户程序中。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：用户态与内核态</span>
</div>
<div class="exam-stem"><p>下列选项中，在用户态执行的是（）。</p>
<p>A. 命令解释程序</p>
<p>B. 缺页处理程序</p>
<p>C. 进程调度程序</p>
<p>D. 时钟中断处理程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>缺页处理和时钟中断都属于中断，在内核态执行；进程调度是操作系统内核进程，无须用户干预，在核心态执行；命令解释程序属于命令接口，是四个选项中唯一能面对用户的，它在用户态执行。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：I/O 管理-键盘输入与中断处理</span>
</div>
<div class="exam-stem"><p>本地用户通过键盘登录系统时，首先获得键盘输入信息的程序是（）。</p>
<p>A. 命令解释程序</p>
<p>B. 中断处理程序</p>
<p>C. 系统调用服务程序</p>
<p>D. 用户登录程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>键盘是典型的通过中断 I/O 方式工作的外设，当用户输入信息时，计算机响应中断并通过中断处理程序获得输入信息。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程管理-进程创建</span>
</div>
<div class="exam-stem"><p>下列选项中，导致创建新进程的操作是（）。</p>
<p>I. 用户登录成功</p>
<p>II. 设备分配</p>
<p>III. 启动程序执行</p>
<p>A. 仅 I 和 II</p>
<p>B. 仅 II 和 III</p>
<p>C. 仅 I 和 III</p>
<p>D. I、II 和 III</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>引起进程创建的事件有：用户登录、作业调度、提供服务、应用请求等。I. 用户登录成功后，系统要为此创建一个用户管理的进程，包括用户桌面、环境等。所有的用户进程会在该进程下创建和管理。II. 设备分配是通过在系统中设置相应的数据结构实现的，不需要创建进程。III. 启动程序执行是典型的引起创建进程的事件。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：操作系统接口-系统调用</span>
</div>
<div class="exam-stem"><p>下列选项中，操作系统提供给应用程序的接口是（）。</p>
<p>A. 系统调用</p>
<p>B. 中断</p>
<p>C. 库函数</p>
<p>D. 原语</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>操作系统提供的接口主要有两类：命令接口和系统调用。系统调用是能完成特定功能的子程序，当应用程序请求操作系统提供某种服务时，便调用具有相应功能的系统调用。库函数则是高级语言中提供的与系统调用对应的函数（也有些库函数与系统调用无关），目的是隐藏访管指令的细节，使系统调用更为方便、抽象。但要注意，库函数属于用户程序而非系统调用，是系统调用的上层。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：请求分页-TLB、缺页中断、LRU 置换、地址转换</span>
</div>
<div class="exam-stem"><p>请求分页管理系统中，假设某进程的页表内容如下表所示（补全）：</p>
<div class="table-wrap"><table><thead><tr>
<th>页号</th><th>页框（Page Frame）号</th><th>有效位（存在位）</th>
</tr></thead><tbody>
<tr><td>0</td><td>101H</td><td>1</td></tr>
<tr><td>1</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>254H</td><td>1</td></tr>
</tbody></table></div>
<p>页面大小为 4KB，一次内存的访问时间是 100ns，一次快表（TLB）的访问时间是 10ns，处理一次缺页的平均时间 10^8 ns（已含更新 TLB 和页表的时间），进程的驻留集大小固定为 2，采用最近最少使用置换算法 (LRU) 和局部淘汰策略。假设</p>
<p>① TLB 初始为空；</p>
<p>② 地址转换时先访问 TLB，若 TLB 未命中，再访问页表（忽略访问页表之后的 TLB 更新时间）；</p>
<p>③ 有效位为 0 表示页面不在内存，产生缺页中断，缺页中断处理后，返回到产生缺页中断的指令处重新执行。</p>
<p>设有虚地址访问序列 2362H、1565H、25A5H，请问：</p>
<p>(1) 依次访问上述三个虚地址，各需多少时间？给出计算过程。</p>
<p>(2) 基于上述访问序列，虚地址 1565H 的物理地址是多少？请说明理由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 页面大小为 4KB，即 2^12，页内地址占虚地址低 12 位，页号占高 4 位。</p>
<p>- 2362H：页号 P=2。访问快表 10ns（初始为空，未命中）→ 访问页表 100ns 得到页框号 254H → 合成物理地址 254362H 后访问主存 100ns，共 10ns+100ns+100ns = 210ns。</p>
<p>- 1565H：页号 P=1。访问快表 10ns 未命中 → 访问页表 100ns，有效位为 0，页面不在内存 → 缺页中断处理 10^8 ns → 重新访问快表 10ns 命中 → 合成物理地址后访问主存 100ns，共 10ns+100ns+10^8ns+10ns+100ns = 100 000 220ns。</p>
<p>- 25A5H：页号 P=2。访问快表 10ns，因之前访问过 2362H，快表中已有 2 号页表项，命中 → 合成物理地址 2545A5H → 访问主存 100ns，共 10ns+100ns = 110ns。</p>
<p>(2) 该进程驻留集大小为 2，访问 2362H 后驻留集中已有 0 号页与 2 号页。访问 1565H 需调入 1 号页，采用 LRU 算法且最近访问的是 2 号页，故淘汰 0 号页，将 1 号页装入页框 101H。合成的物理地址为 101565H。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：I/O 管理-逻辑设备名</span>
</div>
<div class="exam-stem"><p>程序员利用系统调用打开 I/O 设备时，通常使用的设备标识是（）。</p>
<p>A. 逻辑设备名</p>
<p>B. 物理设备名</p>
<p>C. 主设备号</p>
<p>D. 从设备号</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>设备管理具有设备独立性的特点，操作系统以系统调用方式来请求某类设备时，使用的是逻辑设备名。而在程序实际执行时，将逻辑设备名转换为对应的物理设备名。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：系统结构-并行性（单处理机）</span>
</div>
<div class="exam-stem"><p>单处理机系统中，可并行的是（）。</p>
<p>Ⅰ. 进程与进程  Ⅱ. 处理机与设备  Ⅲ. 处理机与通道  Ⅳ. 设备与设备</p>
<p>A. Ⅰ、Ⅱ、Ⅲ</p>
<p>B. Ⅰ、Ⅱ、Ⅳ</p>
<p>C. Ⅰ、Ⅲ、Ⅳ</p>
<p>D. Ⅱ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在单处理机系统（不包含多核的情况）中，同一时刻只能有一个进程占用处理机，因此进程之间不能并行执行。通道是独立于 CPU 的控制输入／输出的设备，两者可以并行，显然，设备与设备之间也是可以并行的。</p></div></div></details>
</div>
</div>"""

BODIES["ch5-2"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 12 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：设备分配和回收</span>
</div>
<div class="exam-stem"><p>对于具备设备独立性的系统，下列叙述中，错误的是（ ）。</p>
<p>A. 可以使用文件名访问物理设备</p>
<p>B. 用户程序使用逻辑设备名访问物理设备</p>
<p>C. 需要建立逻辑设备与物理设备之间的映射关系</p>
<p>D. 更换物理设备后必须修改访问该设备的应用程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>设备可视为特殊文件，选项 A 正确。用户使用 逻辑设备名 来访问物理文件，有利于设备独 立性，选项 B 正确。通过逻辑设备名访问物理设备时，需要建立逻辑设备和物理设备之间 的 映射关系，选项 C 正确。应用程序按逻辑设备名访问设备，再经驱动程序的处理来控制物理设备，若更换物理设备，则只需更换驱动程序，而无须修改应用程序，选项 D 错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：缓冲区</span>
</div>
<div class="exam-stem"><p>下列优化方法中，可以提高文件访问速度的是（ ）。</p>
<p>Ⅰ. 提前读</p>
<p>Ⅱ. 为文件分配连续的簇</p>
<p>Ⅲ. 延迟写</p>
<p>Ⅳ. 采用磁盘高速缓存</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅱ、Ⅲ</p>
<p>C. 仅Ⅰ、Ⅲ、Ⅳ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>II 和 IV 显然均能提高文件访问速度。对于 I，提前读是指在读当前盘块时，将下一个可能要访问的盘块数据读入缓冲区，以便需要时直接从缓冲区中读取，提高了文件的访问速度。对于 III，延迟写是先将写数据写入缓冲区，并置上“延迟写”标志，以备不久之后访问，当缓冲区需要再次被分配出去时才将缓冲区数据写入磁盘，减少了访问磁盘的次数，提高了文件的访问速度，III 也正确，答案选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：DMA</span>
</div>
<div class="exam-stem"><p>系统将数据从磁盘读到内存的过程包括以下操作：</p>
<p>① DMA 控制器发出中断请求</p>
<p>② 初始化 DMA 控制器并启动磁盘</p>
<p>③ 从磁盘传输一块数据到内存缓冲区</p>
<p>④ 执行“DMA 结束”中断服务程序</p>
<p>正确的执行顺序是（ ）。</p>
<p>A. ③→①→②→④</p>
<p>B. ②→③→①→④</p>
<p>C. ②→①→③→④</p>
<p>D. ①→②→④→③</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在开始 DMA 传输时，主机向内存写入 DMA 命令块，向 DMA 控制器写入该命令块的地址，启动 I/O 设备。然后，CPU 继续其他工作，DMA 控制器则继续下去直接操作内存总线，将地址放到总线上开始传输。当整个传输完成后，DMA 控制器中断 CPU。因此执行顺序是 ②→③→①→④ 选 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：SPOOLing</span>
</div>
<div class="exam-stem"><p>下列关于 SPOOLing 技术的叙述中，错误的是（ ）。</p>
<p>A. 需要外存的支持</p>
<p>B. 需要多道程序设计技术的支持</p>
<p>C. 可以让多个作业共享一台独占设备</p>
<p>D. 由用户作业控制设备与输入/输出井之间的数据传送</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>SPOOLing 是利用专门的外围控制机，将低速 I/O 设备上的数据传送到高速磁盘上，或者相反。SPOOLing 的意思是外部设备同时联机操作，又称为假脱机输入／输出操作，是操作系统中采用的一项将独占设备改造成共享设备的技术。高速磁盘即外存，A 正确。SPOOLing 技术需要进行输入/输出操作，单道批处理系统无法满足，B 正确。SPOOLing 技术实现了将独占设备改造成共享设备的技术，C 正确。设备与输入／输出井之间数据的传送是由系统实现的，D 错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：缓冲区</span>
</div>
<div class="exam-stem"><p>在系统内存中设置磁盘缓冲区的主要目的是（ ）。</p>
<p>A. 减少磁盘 I/O 次数</p>
<p>B. 减少平均寻道时间</p>
<p>C. 提高磁盘数据可靠性</p>
<p>D. 实现设备无关性</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>磁盘和内存的速度差异，决定了可以将内存经常访问的文件调入磁盘缓冲区，从高速缓存中复制的访问比磁盘 I/O 的机械操作要快很多。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 47 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：同步问题设计</span>
</div>
<div class="exam-stem"><p>系统中有多个生产者进程和多个消费者进程，共享一个能存放 1000 件产品的环形缓冲区（初始为空）。当缓冲区未满时，生产者进程可以放入其生产的一件产品，否则等待；当缓冲区未空时，消费者进程可以从缓冲区取走一件产品，否则等待。要求一个消费者进程从缓冲区连续取出 10 件产品后，其他消费者进程才可以取产品。请使用信号量 P、V（wait()，signal()）操作实现进程间的互斥与同步，要求写出完整的过程，并说明所用信号量的含义和初值。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>这是典型的生产者和消费者问题，只对典型问题加了一个条件，只需在标准模型上新加一 个信号量，即可完成指定要求。</p>
<p>设置四个变量 consumer_mutex、buffer_mutex、empty 和 full, consumer_mutex 用于一个控制一个消费者进程一个 周期（10 次）内对于缓冲区的控制，初值为 1；buffer_mutex 用于进程单次互斥的访问缓冲区，初值 为 1；empty 代表缓冲区的空位数，初值为 0；full 代表缓冲区的产品数，初值为 1000，具体进 程的描述如下：</p>
<p><code>`</code></p>
<p>semaphore consumer_mutex = 1;</p>
<p>semaphore buffer_mutex = 1;</p>
<p>semaphore full = 0;</p>
<p>semaphore empty = 1000;</p>
<p>Consumer() {</p>
<p>  while (1) {</p>
<p>    P(consumer_mutex);</p>
<p>    for (int i = 0; i &lt; 10; i++) {</p>
<p>      P(full);</p>
<p>      P(buffer_mutex);</p>
<p>      从缓冲区取出产品;</p>
<p>      V(buffer_mutex);</p>
<p>      V(empty);</p>
<p>      消费产品;</p>
<p>    }</p>
<p>    V(consumer_mutex);</p>
<p>  }</p>
<p>}</p>
<p>Producer() {</p>
<p>  while (1) {</p>
<p>    P(empty);</p>
<p>    生产产品;</p>
<p>    P(buffer_mutex);</p>
<p>    将产品放入缓冲区;</p>
<p>    V(buffer_mutex);</p>
<p>    V(full);</p>
<p>  }</p>
<p>}</p>
<p><code>`</code></p>
<p>【评分说明】</p>
<p>①信号量的初值和含义都正确给 2 分。</p>
<p>②生产者之间的互斥操作正确给 1 分；生产者与消费者之间的同步操作正确给 2 分；消费者之间互斥操作正确给 1 分。</p>
<p>③控制消费者连续取产品数量正确给 2 分。</p>
<p>④仅给出经典生产者 - 消费者问题的信号量定义和伪代码描述最多给 3 分。</p>
<p>⑤若考生将题意理解成缓冲区至少有 10 件产品，消费者才能开始取，其他均正确，得 6 分。</p>
<p>⑥部分完全正确，酌情给分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：inode</span>
</div>
<div class="exam-stem"><p>在一个文件被用户进程首次打开的过程中，操作系统需要做的是（ ）。</p>
<p>A. 将文件内容读到内存中</p>
<p>B. 将文件控制块读到内存中</p>
<p>C. 修改文件控制块中的读写权限</p>
<p>D. 将文件的数据缓冲区首指针返回给用户进程</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>一个文件被用户进程首次打开即被执行了 open 操作，会把文件的 FCB 调入内存，而不会把文件内容读到内存中，只有进程希望获取文件内容的时候才会读入文件内容；C、D 明显错误，选 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：缓冲区</span>
</div>
<div class="exam-stem"><p>设系统缓冲区和用户工作区均采用单缓冲，从外设读入 1 个数据块到系统缓冲区的时间为 100，从系统缓冲区读入 1 个数据块到用户工作区的时间为 5，对用户工作区中的 1 个数据块进行分析的时间为 90（如下图所示）。</p>
<p>[图表] 外设 系统缓冲区 用户工作区 100 5 90</p>
<p>进程从外设读入并分析 2 个数据块的最短时间是（ ）。</p>
<p>A. 200</p>
<p>B. 295</p>
<p>C. 300</p>
<p>D. 390</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在 单缓冲 中，数据块 1 从外设到用户工作区的总时间为 105，在这段时间中，数据块 2 没有进行操作。在数据块 1 进行分析处理 时，数据块 2 从外设到用户工作区的总时间为 105，这段时间是并行的。再加上处理数据块 2 的时间 90，总时间为 300，答案为 C。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 23 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：inode</span>
</div>
<div class="exam-stem"><p>用户在删除某文件的过程中，操作系统不可能执行的操作是（ ）。</p>
<p>A. 删除此文件所在的目录</p>
<p>B. 删除与此文件关联的目录项</p>
<p>C. 删除与此文件对应的文件控制块</p>
<p>D. 释放与此文件关联的内存缓冲区</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>此文件所在目录下可能还存在其他文件，因此删除文件时不能（也不需要）删除文件所在的目录，而与此文件关联的目录项和文件控制块需要随着文件一同删除，同时释放文件关联的内存缓冲区。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：I/O 管理-单缓冲与双缓冲</span>
</div>
<div class="exam-stem"><p>某文件占 10 个磁盘块，现要把该文件磁盘块逐个读入主存缓冲区，并送用户区进行分析，假设一个缓冲区与一个磁盘块大小相同，把一个磁盘块读入缓冲区的时间为 100μs，将缓冲区的数据传送到用户区的时间是 50μs，CPU 对一块数据进行分析的时间为 50μs。在单缓冲区和双缓冲区结构下，读入并分析完该文件的时间分别是（）。</p>
<p>A. 1500μs、1000μs</p>
<p>B. 1550μs、1100μs</p>
<p>C. 1550μs、1550μs</p>
<p>D. 2000μs、2000μs</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在单缓冲区中，当上一个磁盘块从缓冲区读入用户区完成时，下一磁盘块才能开始读入，也就是当最后一块磁盘块读入用户区完毕时所用时间为 150×10=1500μs，加上处理最后一个磁盘块的时间 50μs，得 1550μs。在双缓冲中，不存在等待磁盘块从缓冲区读入用户区的问题，10 个磁盘块可以连续从外存读入主存缓冲区，加上将最后一个磁盘块从缓冲区送到用户区的传输时间 50μs 以及处理时间 50μs，也就是 100×10+50+50=1100μs。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程管理-进程创建</span>
</div>
<div class="exam-stem"><p>下列选项中，导致创建新进程的操作是（）。</p>
<p>I. 用户登录成功</p>
<p>II. 设备分配</p>
<p>III. 启动程序执行</p>
<p>A. 仅 I 和 II</p>
<p>B. 仅 II 和 III</p>
<p>C. 仅 I 和 III</p>
<p>D. I、II 和 III</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>引起进程创建的事件有：用户登录、作业调度、提供服务、应用请求等。I. 用户登录成功后，系统要为此创建一个用户管理的进程，包括用户桌面、环境等。所有的用户进程会在该进程下创建和管理。II. 设备分配是通过在系统中设置相应的数据结构实现的，不需要创建进程。III. 启动程序执行是典型的引起创建进程的事件。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：进程同步与互斥-信号量、生产者-消费者</span>
</div>
<div class="exam-stem"><p>三个进程 P1、P2、P3（补全）互斥使用一个包含 N（N&gt;0）（补全）个单元的缓冲区。P1（补全）每次用 <code>produce()</code> 生成一个正整数并用 <code>put()</code> 送入缓冲区某一空单元中；P2（补全）每次用 <code>getodd()</code> 从该缓冲区中取出一个奇数并用 <code>countodd()</code> 统计奇数个数；P3（补全）每次用 <code>geteven()</code> 从该缓冲区中取出一个偶数并用 <code>counteven()</code> 统计偶数个数。请用信号量机制实现这三个进程的同步与互斥活动，并说明所定义信号量的含义。要求用伪代码描述。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>定义信号量：<code>odd = 0</code>（控制 P1 与 P2 之间奇数的同步）、<code>even = 0</code>（控制 P1 与 P3 之间偶数的同步）、<code>empty = N</code>（空缓冲区数量）、<code>mutex = 1</code>（互斥使用缓冲区）。</p>
<p><code>`</code></p>
<p>semaphore odd = 0, even = 0, empty = N, mutex = 1;</p>
<p>P1() {</p>
<p>    while (1) {</p>
<p>        x = produce();          // 生成一个数</p>
<p>        P(empty);               // 判断缓冲区是否有空单元</p>
<p>        P(mutex);               // 申请缓冲区使用权</p>
<p>        put(x);</p>
<p>        V(mutex);               // 释放缓冲区</p>
<p>        if (x % 2 == 0)</p>
<p>            V(even);            // 偶数，通知 P3</p>
<p>        else</p>
<p>            V(odd);             // 奇数，通知 P2</p>
<p>    }</p>
<p>}</p>
<p>P2() {</p>
<p>    while (1) {</p>
<p>        P(odd);                 // 等待奇数</p>
<p>        P(mutex);</p>
<p>        x = getodd();</p>
<p>        V(mutex);</p>
<p>        V(empty);               // 多出一个空单元</p>
<p>        countodd();</p>
<p>    }</p>
<p>}</p>
<p>P3() {</p>
<p>    while (1) {</p>
<p>        P(even);                // 等待偶数</p>
<p>        P(mutex);</p>
<p>        x = geteven();</p>
<p>        V(mutex);</p>
<p>        V(empty);</p>
<p>        counteven();</p>
<p>    }</p>
<p>}</p>
<p><code>`</code></p></div></div></details>
</div>
</div>"""

BODIES["ch5-3"] = r"""<div class="panel">
<h2 class="sec">真题 · 知识点对应（共 32 题）</h2>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：访存过程</span>
</div>
<div class="exam-stem"><p>下列因素中，影响请求分页系统有效（平均）访存时间的是（ ）。</p>
<p>Ⅰ. 缺页率</p>
<p>Ⅱ. 磁盘读写时间</p>
<p>Ⅲ. 内存访问时间</p>
<p>Ⅳ. 执行缺页处理程序的 CPU 时间</p>
<p>A. 仅Ⅱ、Ⅲ</p>
<p>B. 仅Ⅰ、Ⅳ</p>
<p>C. 仅Ⅰ、Ⅲ、Ⅳ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ和Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>I 影响缺页中断的频率，缺页率越高，平均访存时间越长；Ⅱ 和 Ⅳ 影响缺页中断的处理时 间，中断处理时间越长，平均访存时间越长；皿影响访问页表和访问目标物理地址的时间， 故Ⅰ、Ⅱ、Ⅲ 和Ⅳ 均正确。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2020 统考 · 第 24 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件物理结构</span>
</div>
<div class="exam-stem"><p>下列选项中，支持文件长度可变、随机访问的磁盘存储空间分配方式是（ ）。</p>
<p>A. 索引分配</p>
<p>B. 链接分配</p>
<p>C. 连续分配</p>
<p>D. 动态分区分配</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>索引分配 支持变长的文件，同时可以随机访问文件的指定数据块，选项 A 正确。链接分配 不支持随机访问，需要依靠指针依次访问，选项 B 错误。连续分配的文件长度固定，不支持 可变文件长度（连续分配的文件长度虽然也可变，但是需大量移动数据，代价较大，相比之 下不太合适），选项 C 错误。动态分区分配是内存管理方式，不是磁盘空间的管理方式，选 项 D 错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 44 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：机械硬盘、CHS地址、IO软件层次</span>
</div>
<div class="exam-stem"><p>某计算机系统中的磁盘有 300 个柱面，每个柱面有 10 个磁道，每个磁道有 200 个扇区，扇区大小为 512B。文件系统的每个簇包含 2 个扇区。请回答下列问题：</p>
<p>(1) 磁盘的容量是多少？</p>
<p>(2) 假设磁头在 85 号柱面上，此时有 4 个磁盘访问请求，簇号分别为 100260、60005、101660 和 110560。若采用最短寻道时间优先 (SSTF) 调度算法，则系统访问簇的先后次序是什么？</p>
<p>(3) 第 100530 簇在磁盘上的物理地址是什么？将簇号转换成磁盘物理地址的过程是由 I/O 系统的什么程序完成的？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）磁盘容量 = 磁盘的柱面数每个柱面的磁道数每个磁道的扇区数每个扇区的大小 =</p>
<p>(300×10×200×512/1024)KB=3×10^5KB</p>
<p>。</p>
<p>2）磁头在 85 号柱面上，对 SSTF 算法而言，总是访问当前柱面距离最近的地址。注意每 个簇包含 2 个扇区，通过计算得到，85 号柱面对应的簇号为 85000～85999。通过比较得 出，系统最先访问离 85000～85999 最近的 100260，随后访问离 100260 最近的 101660， 然后访问 110560，最后访问 60005。顺序为 100260、101660、110560、60005。</p>
<p>3）参考 CHS 地址，第 100530 簇在磁盘上的物理地址由其所在的柱面号、磁道号、扇区号构成。</p>
<p>柱面号= ⌊簇号/每个柱面的簇数⌋ = ⌊100530/(10×200/2)⌋ = 100。</p>
<p>磁道号 = ⌊(簇号%每个柱面的簇数)/每个磁道的簇数⌋ = ⌊530/(200/2)⌋ = 5。</p>
<p>扇区号 = 扇区地址%每个磁道的扇区数 = (530×2) % 200 = 60。</p>
<p>将簇号转换成磁盘物理地址的过程由磁盘驱动程序完成。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2019 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：外存空间管理</span>
</div>
<div class="exam-stem"><p>下列选项中，可用于文件系统管理空闲磁盘块的数据结构是（ ）。</p>
<p>Ⅰ. 位图</p>
<p>Ⅱ. 索引结点</p>
<p>Ⅲ. 空闲磁盘块链</p>
<p>Ⅳ. 文件分配表 (FAT)</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅰ、Ⅲ、Ⅳ</p>
<p>C. 仅Ⅰ、Ⅲ</p>
<p>D. 仅Ⅱ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>传统的文件系统 管理空间磁盘的方法 包括空闲表法、空闲链表法、位示图和成组链接法，Ⅰ、Ⅲ 正确。文件分配表（FAT）的表项与物理磁盘块一一对应，并且可以用一个特殊的数字 -1 表示文件的最后一块，用 -2 表示这个磁盘块是空闲的（当然，规定用 -3、-4 来表示也是可行的）。因此文件分配表（FAT）不仅记录了文件中各个块的先后链接关系，同时还标记了空闲的磁盘块，操作系统可以通过 FAT 对文件存储空间进行管理，Ⅳ正确。索引结点是操作系统为了实现文件名与文件信息分开而设计的数据结构，存储了文件描述信息，索引结点属于文件目录管理部分的内容，Ⅱ错误。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：缓冲区</span>
</div>
<div class="exam-stem"><p>下列优化方法中，可以提高文件访问速度的是（ ）。</p>
<p>Ⅰ. 提前读</p>
<p>Ⅱ. 为文件分配连续的簇</p>
<p>Ⅲ. 延迟写</p>
<p>Ⅳ. 采用磁盘高速缓存</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅱ、Ⅲ</p>
<p>C. 仅Ⅰ、Ⅲ、Ⅳ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>II 和 IV 显然均能提高文件访问速度。对于 I，提前读是指在读当前盘块时，将下一个可能要访问的盘块数据读入缓冲区，以便需要时直接从缓冲区中读取，提高了文件的访问速度。对于 III，延迟写是先将写数据写入缓冲区，并置上“延迟写”标志，以备不久之后访问，当缓冲区需要再次被分配出去时才将缓冲区数据写入磁盘，减少了访问磁盘的次数，提高了文件的访问速度，III 也正确，答案选 D。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：磁盘调度算法</span>
</div>
<div class="exam-stem"><p>系统总是访问磁盘的某个磁道而不响应对其他磁道的访问请求，这种现象称为磁臂黏着。下列磁盘调度算法中，不会导致磁臂粘着的是（ ）。</p>
<p>A. 先来先服务 (FCFS)</p>
<p>B. 最短寻道时间优先 (SSTF)</p>
<p>C. 扫描算法 (SCAN)</p>
<p>D. 循环扫描算法 (CSCAN)</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>参考 机械硬盘调度算法，当系统总是持续出现某个磁道的访问请求时，均持续满足最短寻道时间优先、扫描算法和循环扫描算法的访问条件，会一直服务该访问请求。因此，先来先服务按照请求次序进行调度，比较公平，故选 A。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2018 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程状态</span>
</div>
<div class="exam-stem"><p>下列选项中，可能导致当前进程 P 阻塞的事件是（  ）。</p>
<p>Ⅰ.进程 P 申请临界资源</p>
<p>Ⅱ.进程 P 从磁盘读数据</p>
<p>Ⅲ.系统将 CPU 分配给高优先级的进程</p>
<p>A. 仅Ⅰ</p>
<p>B. 仅Ⅱ</p>
<p>C. 仅Ⅰ、Ⅱ</p>
<p>D. Ⅰ、Ⅱ、Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 进程的状态转化，进程等待某资源为可用（不包括处理机）或等待输入／输出完成均会进入阻塞状态，故 I、II 正确；III 中情况发生时，进程进入就绪状态，故 III 错误，答案选 C。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：DMA</span>
</div>
<div class="exam-stem"><p>系统将数据从磁盘读到内存的过程包括以下操作：</p>
<p>① DMA 控制器发出中断请求</p>
<p>② 初始化 DMA 控制器并启动磁盘</p>
<p>③ 从磁盘传输一块数据到内存缓冲区</p>
<p>④ 执行“DMA 结束”中断服务程序</p>
<p>正确的执行顺序是（ ）。</p>
<p>A. ③→①→②→④</p>
<p>B. ②→③→①→④</p>
<p>C. ②→①→③→④</p>
<p>D. ①→②→④→③</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在开始 DMA 传输时，主机向内存写入 DMA 命令块，向 DMA 控制器写入该命令块的地址，启动 I/O 设备。然后，CPU 继续其他工作，DMA 控制器则继续下去直接操作内存总线，将地址放到总线上开始传输。当整个传输完成后，DMA 控制器中断 CPU。因此执行顺序是 ②→③→①→④ 选 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：磁盘格式化</span>
</div>
<div class="exam-stem"><p>下列选项中，磁盘逻辑格式化程序所做的工作是（ ）。</p>
<p>Ⅰ. 对磁盘进行分区</p>
<p>Ⅱ. 建立文件系统的根目录</p>
<p>Ⅲ. 确定磁盘扇区校验码所占位数</p>
<p>Ⅳ. 对保存空闲磁盘块信息的数据结构进行初始化</p>
<p>A. 仅Ⅱ</p>
<p>B. 仅Ⅱ、Ⅳ</p>
<p>C. 仅Ⅲ、Ⅳ</p>
<p>D. 仅Ⅰ、Ⅱ、Ⅳ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>一个新的磁盘是一个空白盘，必须分成扇区以便磁盘控制器能读和写，这个过程称为 物理格式化。低级格式化为磁盘的每个扇区采用特别的数据结构，包括校验码，III 错误。为了使用磁盘存储文件，操作系统还需要将其数据结构记录在磁盘上。这分为两步。第一步是将磁盘分为由一个或多个柱面组成的分区，每个分区可以作为一个独立的磁盘，I 错误。在分区之后，第二步是 逻辑格式化（创建文件系统）。在这一步，操作系统将初始的文件系统数据结构存储到磁盘上。这些数据结构包括空闲和已分配的空间和一个初始 为空的目录，II、IV 正确。所以选 B。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2017 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：外存空间管理</span>
</div>
<div class="exam-stem"><p>某文件系统的簇和磁盘扇区大小分别为 1KB 和 512B。若一个文件的大小为 1026B，则系统分配给该文件的磁盘空间大小是（ ）。</p>
<p>A. 1026B</p>
<p>B. 1536B</p>
<p>C. 1538B</p>
<p>D. 2048B</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在文件系统中，磁盘空间 以簇为单位 分配，每个簇的大小为 1KB（1024B）。而磁盘扇区大小为 512B，但分配时只考虑簇的整数倍。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2016 统考 · 第 47 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：目录、外存空间管理</span>
</div>
<div class="exam-stem"><p>某磁盘文件系统使用链接分配方式组织文件，簇大小为 4KB。目录文件的每个目录项包括文件名和文件的第一个簇号，其他簇号存放在文件分配表 FAT 中。</p>
<p>(1) 假定目录树如下图所示，各文件占用的簇号及顺序如下表所示，其中 dir、dir1 是目录，file1、file2 是用户文件。请给出所有目录文件的内容。</p>
<p>[图表] dir dir1 file1 file2 文件名 簇号 dir 1 dir1 48 file1 100、106、108 file2 200、201、202</p>
<p>(2) 若 FAT 的每个表项仅存放簇号，占 2 个字节，则 FAT 的最大长度为多少字节？该文件系统支持的文件长度最大是多少？</p>
<p>(3) 系统通过目录文件和 FAT 实现对文件的按名存取，说明 file1 的 106、108 两个簇号分别存放在 FAT 的哪个表项中。</p>
<p>(4) 假设仅 FAT 和 dir 目录文件已读入内存，若需将文件 dir/dir1/file1 的第 5000 个字节读入内存，则要访问哪几个簇？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）两个目录文件 dir 和 dirl 的内容如下表所示。（3 分）</p>
<p>[图表] dir1 48 文件名 簇号 dir 目录文件 file1 100 文件名 簇号 dir1 目录文件 file2 200</p>
<p>【评分说明】每个目录项的内容正确给 1 分，共 3 分。</p>
<p>2）由于 FAT 的簇号为 2 个字节，即 16 比特，因此在 FAT 表中最多允许 2¹⁶（65536）个表项，一个 FAT 文件最多包含 2¹⁶（65536）个簇。FAT 的最大长度为 2¹⁶×2B=128KB。（1 分）文件的最大长度是 2¹⁶×4KB=256MB。（1 分）</p>
<p>【评分说明】若考生考虑到文件结束标志、坏块标志等，且答案正确，同样给分。</p>
<p>3）在 FAT 的每个表项中存放下一个簇号。file1 的簇号 106 存放在 FAT 的 100 号表项中，（1 分）簇号 108 存放在 FAT 的 106 号表项中。（1 分）</p>
<p>4）先在 dir 目录文件里找到 dir1 的簇号，然后读取 48 号簇，得到 dir1 目录文件，接着找到 file1 的第一个簇号，据此在 FAT 里查找 file1 的第 5000 个字节所在的簇号，最后访问磁盘中的该簇。因此，需要访问目录文件 dir1 所在的 48 号簇，（1 分）及文件 file1 的 106 号簇。（1 分）</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：磁盘调度算法</span>
</div>
<div class="exam-stem"><p>某硬盘有 200 个磁道（最外侧磁道号为 0），磁道访问请求序列为：130，42，180，15，199，当前磁头位于第 58 号磁道并从外侧向内侧移动。按照 SCAN 调度方法处理完上述请求后，磁头移过的磁道数是（ ）。</p>
<p>A. 208</p>
<p>B. 287</p>
<p>C. 325</p>
<p>D. 382</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>SCAN 算法就是电梯调度算法。顾名思义，如果开始时磁头向外移动就一直要到最外侧，然后再返回向内侧移动，就像电梯若往下则一直要下到最底层需求才会再上升一样。当期磁头位于 58 号并从外侧向内侧移动，先依次访问 130 和 199, 然后再返回向外侧移动，依次访问 42 和 15, 故磁头移过的磁道数是：(199-58)+(199-15) = 325。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：位图法</span>
</div>
<div class="exam-stem"><p>文件系统用 位图法 表示磁盘空间的分配情况，位图存于磁盘的 32～127 号块中，每个盘块占 1024 个字节，盘块和块内字节均从 0 开始编号。假设要释放的盘块号为 409612，则位图中要修改的位所在的盘块号和块内字节序号分别是（ ）。</p>
<p>A. 81、1</p>
<p>B. 81、2</p>
<p>C. 82、1</p>
<p>D. 82、2</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>盘块号＝起始块号 + ⌊盘块号/(1024x8)」= 32 + ⌊409612/(1024x8)」= 32 + 50 = 82，这里问的是块内字节号而不是位号，因此还需要除以 8（1 字节=8 位），块内字节号= ⌊（盘块号%(1024x8))/8」= 1。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件物理结构</span>
</div>
<div class="exam-stem"><p>在文件的索引节点中存放直接索引指针 10 个，一级和二级索引指针各 1 个。磁盘块大小为 1KB，每个索引指针占 4 个字节。若某文件的索引节点已在内存中，则把该文件偏移量（按字节编址）为 1234 和 307400 处所在的磁盘块读入内存，需访问的磁盘块个数分别是（ ）。</p>
<p>A. 1、2</p>
<p>B. 1、3</p>
<p>C. 2、3</p>
<p>D. 2、4</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 混合索引：</p>
<p>其中 10 个直接索引指针指向的数据块大小为 10×1KB = 10KB。</p>
<p>每个索引指针占 4B，则每个磁盘块可存放 1KB/4B = 256 个索引指针，一级索引指针指向的数据块大小为 256×1KB = 256KB，二级索引指针指向的数据块大小为 256×256×1KB = 216KB = 64MB。</p>
<p>按字节编址，偏移量为 1234 时，因 1234B &lt; 10KB，则由直接索引指针可得到其所在的磁盘块地址。文件的索引结点已在内存中，则地址可直接得到，故仅需 1 次访盘即可。</p>
<p>偏移量为 307400 时，因 10KB+256KB &lt; 307400B &lt; 64MB，可知该偏移量的内容在二级索引指针所指向的某个磁盘块中，索引结点已在内存中，故先访盘 2 次得到文件所在的磁盘块地址，再访盘 1 次即可读出内容，故共需 3 次访盘。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2015 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：缓冲区</span>
</div>
<div class="exam-stem"><p>在系统内存中设置磁盘缓冲区的主要目的是（ ）。</p>
<p>A. 减少磁盘 I/O 次数</p>
<p>B. 减少平均寻道时间</p>
<p>C. 提高磁盘数据可靠性</p>
<p>D. 实现设备无关性</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>磁盘和内存的速度差异，决定了可以将内存经常访问的文件调入磁盘缓冲区，从高速缓存中复制的访问比磁盘 I/O 的机械操作要快很多。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：文件物理结构</span>
</div>
<div class="exam-stem"><p>文件 F 由 200 条记录组成，记录从 1 开始编号。用户打开文件后，欲将内存中的一条记录插入文件 F 中，作为其第 30 条记录。请回答下列问题，并说明理由。</p>
<p>(1) 若文件系统采用连续分配方式，每个磁盘块存放一条记录，文件 F 存储区域前后均有足够的空闲磁盘空间，则完成上述插入操作最少需要访问多少次磁盘块？F 的文件控制块内容会发生哪些改变？</p>
<p>(2) 若文件系统采用链接分配方式，每个磁盘块存放一条记录和一个链接指针，则完成上述插入操作需要访问多少次磁盘块？若每个存储块大小为 1KB，其中 4B 存放链接指针，则该文件系统支持的文件最大长度是多少？</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>原页面未单独给出（参考答案见解析原文）</p></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>1）系统采用顺序分配方式时，插入记录需要移动其他的记录块，整个文件共有 200 条记录，要插入新记录作为第 30 条，而存储区前后均有足够的磁盘空间，且要求最少的访问存储块数，则要把文件前 29 条记录前移，若算访盘次数移动一条记录读出和存回磁盘各是一次访盘，29 条记录共访盘 58 次，存回第 30 条记录访盘 1 次，共访盘 59 次。（1 分）</p>
<p>F 的文件控制区的起始块号和文件长度的内容会因此改变。（1 分）</p>
<p>2）文件系统采用链接分配方式时，插入记录并不用移动其他记录，只需找到相应的记录，修改指针即可。插入的记录为其第 30 条记录，那么 需要找到文件系统的第 29 块，一共需要访盘 29 次，然后把第 29 块的下块地址部分赋给新块，把新块存回内存会访盘 1 次，然后修改内存中第 29 块的下块地址字段，再存回磁盘（1 分），一共访盘 31 次。（1 分）</p>
<p>4 字节共 32 位，可以寻址 232=4G 块存储块，每块的大小为 1KB，即 1024B，其中下块地址部分占 4B，数据部分占 1020B，那么该系统的文件最大长度是 4G×1020B=4080GB。（2 分）</p>
<p>【评分说明】</p>
<p>①第 1 小题的第 2 小问，若答案中不包含文件的起始地址和文件大小，则不给分。</p>
<p>②若按 1024×232B=4096GB 计算最大长度，给 1 分。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程间通信</span>
</div>
<div class="exam-stem"><p>下列关于管道（Pipe）通信的叙述中，正确的是（  ）。</p>
<p>A. 一个管道可实现双向数据传输</p>
<p>B. 管道的容量仅受磁盘容量大小限制</p>
<p>C. 进程对管道进行读操作和写操作都可能被阻塞</p>
<p>D. 一个管道只能有一个读进程或一个写进程对其操作</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>管道 实际上是一种固定大小的缓冲区，管道对于管道两端的进程而言，就是一个文件，但它不是普通的文件，它不属于某种文件系统，而是自立门户，单独构成一种文件系统，并且只存在于内存中。它是一种 半双工 的进程通信机制：同一时刻只能有一个方向的数据流动，因此一个管道 不能 实现双向数据传输，要实现父子进程双向通信必须建立两个管道，选项 A 错误。管道的容量通常为内存中的一页，受内存大小限制而不是磁盘容量限制，选项 B 错误。当管道满时写进程会被阻塞，当管道空时读进程会被阻塞，读、写都可能阻塞，选项 C 正确。一个管道允许多个进程对其进行读或写（只需互斥访问），并不限定只能有一个读进程或一个写进程，选项 D 错误。因此选 C。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 27 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：外存空间管理、位图法</span>
</div>
<div class="exam-stem"><p>现有一个容量为 10GB 的磁盘分区，磁盘空间以簇 (Cluster) 为单位进行分配，簇的大小为 4KB，若采用位图法管理该分区的空闲空间，即用一位 (bit) 标识一个簇是否被分配，则存放该位图所需簇的个数为（ ）。</p>
<p>A. 80</p>
<p>B. 320</p>
<p>C. 80K</p>
<p>D. 320K</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>簇 的总数为 10GB/4KB = 2.5M, 用一位标识一簇是否被分配，则整个磁盘共需要 2.5M 位，即需要 2.5M/8 =320KB, 因此共需要 320KB/4KB = 80 个簇，选 A。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2014 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：进程状态</span>
</div>
<div class="exam-stem"><p>一个进程的读磁盘操作完成后，操作系统针对该进程必做的是（  ）。</p>
<p>A. 修改进程状态为就绪态</p>
<p>B. 降低进程优先级</p>
<p>C. 给进程分配用户内存空间</p>
<p>D. 增加进程时间片大小</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>本题考察 状态种类，进程申请读磁盘操作的时候，因为要等待 I/O 操作完成，会把自身阻塞，此时进程就变为了阻塞状态，当 I/O 操作完成后，进程得到了想要的资源，就会从阻塞态转换到就绪态（这是操作系统的行为）。而降低进程优先级、分配用户内存空间和增加进程的时间片大小都不一定会发生，选 A。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2013 统考 · 第 25 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：CHS地址、IO软件层次</span>
</div>
<div class="exam-stem"><p>用户程序发出磁盘 I/O 请求后，系统的处理流程是：用户程序→系统调用处理程序→设备驱动程序→中断处理程序。其中，计算数据所在磁盘的柱面号、磁头号、扇区号的程序是（ ）。</p>
<p>A. 用户程序</p>
<p>B. 系统调用处理程序</p>
<p>C. 设备驱动程序</p>
<p>D. 中断处理程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>计算磁盘号、磁头号和扇区号的工作是由 设备驱动程序 完成的。题中的功能因设备硬件的不同而不同，因此应由厂家提供的设备驱动程序实现。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：文件系统-索引结构、FCB、最大文件长度</span>
</div>
<div class="exam-stem"><p>某文件系统空间的最大容量为 4TB（1TB= 2^40 B）（补全），以磁盘块为基本分配单位。磁盘块大小为 1KB。文件控制块 (FCB) 包含一个 512B 的索引表区。请回答下列问题。</p>
<p>(1) 假设索引表区仅采用直接索引结构，索引表区存放文件占用的磁盘块号，索引表项中块号最少占多少字节？可支持的单个文件最大长度是多少字节？</p>
<p>(2) 假设索引表区采用如下结构：第 0～7 字节采用 &lt;起始块号，块数&gt; 格式表示文件创建时预分配的连续存储空间，其中起始块号占 6B，块数占 2B；剩余 504 字节采用直接索引结构，一个索引项占 6B，那么可支持的单个文件最大长度是多少字节？为了使单个文件的长度达到最大，请指出起始块号和块数分别所占字节数的合理值并说明理由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 4TB / 1KB = 2^40 / 2^10 = 2^30 块，块号需 30 位，最少占 4 字节（⌈30/8⌉=4）。索引表区 512B，可容纳 512/4 = 128 个直接索引项，故单个文件最大长度 = 128 × 1KB = 128KB。</p>
<p>(2) 起始块号占 6B、块数占 2B 时：连续存储空间最多可表示 2^16 - 1 = 65535 块；剩余 504B 采用直接索引，一个索引项 6B，共 504/6 = 84 项，可索引 84 块。故单个文件最大长度 = (65535 + 84) × 1KB = 64MB + 84KB（即 65619KB）。</p>
<p>为使单个文件长度达到最大，应让连续区的块数字段表示的空间尽可能接近系统最大容量 4TB。合理值为起始块号占 4B、块数占 4B：起始块号 4B 可寻址 2^32 个磁盘块，即覆盖整个 4TB 文件系统空间；块数 4B 也可表示最多 2^32 个磁盘块（4TB），从而使文件长度达到上限。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 32 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：磁盘 I/O 性能-改善措施</span>
</div>
<div class="exam-stem"><p>下列选项中，不能改善磁盘设备 I/O 性能的是（）。</p>
<p>A. 重排 I/O 请求次序</p>
<p>B. 在一个磁盘上设置多个分区</p>
<p>C. 预读和滞后写</p>
<p>D. 优化文件物理块的分布</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>对于 A，重排 I/O 请求次序也就是进行 I/O 调度，从而使进程之间公平地共享磁盘访问，减少 I/O 完成所需要的平均等待时间。对于 C，缓冲区结合预读和滞后写技术对于具有重复性及阵发性的 I/O 进程改善磁盘 I/O 性能很有帮助。对于 D，优化文件物理块的分布可以减少寻找时间与延迟时间，从而提高磁盘性能。在一个磁盘上设置多个分区与改善设备 I/O 性能并无多大联系，相反还会带来处理的复杂和降低利用率。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2012 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：系统调用-read 系统调用流程</span>
</div>
<div class="exam-stem"><p>若一个用户进程通过 read 系统调用读取一个磁盘文件中的数据，则下列关于此过程的叙述中，正确的是（）。</p>
<p>Ⅰ. 若该文件的数据不在内存中，则该进程进入睡眠等待状态</p>
<p>Ⅱ. 请求 read 系统调用会导致 CPU 从用户态切换到核心态</p>
<p>Ⅲ. read 系统调用的参数应包含文件的名称</p>
<p>A. 仅Ⅰ、Ⅱ</p>
<p>B. 仅Ⅰ、Ⅲ</p>
<p>C. 仅Ⅱ、Ⅲ</p>
<p>D. Ⅰ、Ⅱ和Ⅲ</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>对于 I，当所读文件的数据不在内存时，产生中断（缺页中断），原进程进入阻塞状态，直到所需数据从外存调入内存后，才将该进程唤醒。对于 II，read 系统调用通过陷入将 CPU 从用户态切换到核心态，从而获取操作系统提供的服务。对于Ⅲ，要读一个文件首先要用 open 系统调用打开该文件。open 中的参数包含文件的路径名与文件名，而 read 只需要使用 open 返回的文件描述符，并不使用文件名作为参数。read 要求用户提供三个输入参数：①文件描述符 fd；②buf 缓冲区首址；③传送的字节数 n。read 的功能是试图从 fd 所指示的文件中读入 n 个字节的数据，并将它们送至由指针 buf 所指示的缓冲区中。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 46 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：文件系统-物理结构（连续/链式/索引）、FCB 存储方式</span>
</div>
<div class="exam-stem"><p>某文件系统为一级目录结构，文件的数据一次性写入磁盘，已写入的文件不可修改，但可多次创建新文件。请回答如下问题∶</p>
<p>(1) 在连续、链式、索引三种（补全）文件的数据块组织方式中。哪种更合适？要求说明理由。为定位文件数据块，需要在 FCB 中设计哪些相关描述字段？</p>
<p>(2) 为快速找到文件，对于 FCB，是集中存储好，还是与对应的文件数据块连续存储好？要求说明理由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 连续结构更合适。因为文件一次性写入、不可修改，不存在插入问题，连续结构可满足一次性写入磁盘，且减少了其他不必要的空间开销，顺序查找读取速度最快、支持随机访问。FCB 中需设计文件数据块的起始块号和文件长度（块数）等字段。</p>
<p>(2) FCB 集中存储好。目录存放在磁盘上，检索目录需访问磁盘，速度较慢；集中存储将文件控制块集中存放，可减少目录所占磁盘块数，从而减少检索目录时的磁盘 I/O 次数和磁头移动次数，加快文件检索速度。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 31 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：I/O 管理-单缓冲与双缓冲</span>
</div>
<div class="exam-stem"><p>某文件占 10 个磁盘块，现要把该文件磁盘块逐个读入主存缓冲区，并送用户区进行分析，假设一个缓冲区与一个磁盘块大小相同，把一个磁盘块读入缓冲区的时间为 100μs，将缓冲区的数据传送到用户区的时间是 50μs，CPU 对一块数据进行分析的时间为 50μs。在单缓冲区和双缓冲区结构下，读入并分析完该文件的时间分别是（）。</p>
<p>A. 1500μs、1000μs</p>
<p>B. 1550μs、1100μs</p>
<p>C. 1550μs、1550μs</p>
<p>D. 2000μs、2000μs</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在单缓冲区中，当上一个磁盘块从缓冲区读入用户区完成时，下一磁盘块才能开始读入，也就是当最后一块磁盘块读入用户区完毕时所用时间为 150×10=1500μs，加上处理最后一个磁盘块的时间 50μs，得 1550μs。在双缓冲中，不存在等待磁盘块从缓冲区读入用户区的问题，10 个磁盘块可以连续从外存读入主存缓冲区，加上将最后一个磁盘块从缓冲区送到用户区的传输时间 50μs 以及处理时间 50μs，也就是 100×10+50+50=1100μs。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：内存管理-抖动（thrashing）</span>
</div>
<div class="exam-stem"><p>当系统发生抖动 (thrashing) 时，可以采取的有效措施是（）。</p>
<p>I. 撤销部分进程</p>
<p>II. 增加磁盘交换区的容量</p>
<p>III. 提高用户进程的优先级</p>
<p>A. 仅 I</p>
<p>B. 仅 II</p>
<p>C. 仅 III</p>
<p>D. 仅 I、II</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>在具有对换功能的操作系统中，通常把外存分为文件区和对换区。前者用于存放文件，后者用于存放从内存换出的进程。抖动现象是指刚刚被换出的页很快又要被访问，为此又要换出其他页，而该页又很快被访问，如此频繁地置换页面，以致大部分时间都花在页面置换上，引起系统性能下降。撤销部分进程可以减少所要用到的页面数，防止抖动。对换区大小和进程优先级都与抖动无关。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：内存管理-缺页处理</span>
</div>
<div class="exam-stem"><p>在缺页处理过程中，操作系统执行的操作可能是（）。</p>
<p>I、修改页表</p>
<p>II、磁盘 I/O</p>
<p>III、分配页框</p>
<p>A. 仅 I、II</p>
<p>B. 仅 II</p>
<p>C. 仅 III</p>
<p>D. I、II 和 III</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>D</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>缺页中断产生后，需要在内存中找到空闲页框并分配给需要访问的页（可能涉及页面置换），之后缺页中断处理程序调用设备驱动程序做磁盘 I/O，将位于外存上的页面调入内存，调入后需要修改页表，将页表中代表该页是否在内存的标志位（或有效位）置为 1，并将物理页框号填入相应位置，若必要还需修改其他相关表项等。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2011 统考 · 第 26 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：I/O 软件层次-磁盘 I/O 处理流程</span>
</div>
<div class="exam-stem"><p>用户程序发出磁盘 I/O 请求后，系统的正确处理流程是（）。</p>
<p>A. 用户程序→系统调用处理程序→中断处理程序→设备驱动程序</p>
<p>B. 用户程序→系统调用处理程序→设备驱动程序→中断处理程序</p>
<p>C. 用户程序→设备驱动程序→系统调用处理程序→中断处理程序</p>
<p>D. 用户程序→设备驱动程序→中断处理程序→系统调用处理程序</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>I/O 软件一般从上到下分为四个层次：用户层、与设备无关的软件层、设备驱动程序以及中断处理程序。与设备无关的软件层也就是系统调用的处理程序。</p>
<p>当用户使用设备时，首先在用户程序中发起一次系统调用，操作系统的内核接到该调用请求后请求调用处理程序进行处理，再转到相应的设备驱动程序，当设备准备好或所需数据到达后设备硬件发出中断，将数据按上述调用顺序逆向回传到用户程序中。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 45 题</span>
<span class="chip">综合应用题</span>
<span class="chip pt">考查点：磁盘调度-CSCAN、磁盘空闲空间管理（位示图）、Flash 存储器</span>
</div>
<div class="exam-stem"><p>假设计算机系统采用 CSCAN（循环扫描）磁盘调度策略，使用 2KB 的内存空间记录 16384 个磁盘块的空闲状态。</p>
<p>(1) 请说明在上述条件如何进行磁盘块空闲状态的管理。</p>
<p>(2) 设某单面磁盘的旋转速度为 6000rpm，每个磁道有 100 个扇区，相邻磁道间的平均移动的时间为 1ms。若在某时刻，磁头位于 100 号磁道处，并沿着磁道号增大的方向移动（见下图），磁道号的请求队列为 50, 90, 30, 120，对请求队列中的每个磁道需读取 1 个随机分布的扇区，则读完这个扇区点共需要多少时间？需要给出计算过程。</p>
<p>(3) 如果将磁盘替换为随机访问的 Flash 半导体存储器（如 U 盘、SSD 等），是否有比 CSCAN 更高效的磁盘调度策略？若有，给出磁盘调度策略的名称并说明理由；若无，说明理由。</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>参考答案</b><br><p>标准答案（原页面未提供，取自公开真题答案）：</p>
<p>(1) 采用位示图（位图）管理。2KB = 16384 bit，用 16384 个二进制位对应 16384 个磁盘块，每位取 0/1 表示对应磁盘块空闲/占用。</p>
<p>(2) CSCAN 单向扫描：磁头从 100 号磁道沿增大方向移动，先访问 120，然后回到 0 号磁道方向依次访问 30、50、90（原题配图所示）。移动磁道数 = (120-100) + (120-30) + (50-30) + (90-50) = 20+90+20+40 = 170，寻道时间 = 170×1ms = 170ms。磁盘转速 6000rpm = 100 转/秒，每转 10ms，平均旋转延迟 = 5ms，4 个扇区共 20ms。每磁道 100 个扇区，读取一个扇区的时间 = 10ms/100 = 0.1ms，4 个扇区共 0.4ms。总时间 = 170 + 20 + 0.4 = 190.4ms。</p>
<p>(3) 有，采用 FCFS（先来先服务）策略。Flash 半导体存储器采用随机访问，不存在磁盘的寻道时间和旋转延迟，按 I/O 请求先后顺序服务即可，无需使用 CSCAN 等磁盘调度算法。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2010 统考 · 第 30 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件系统-混合索引结构</span>
</div>
<div class="exam-stem"><p>设文件索引结点中有 7 个地址项，其中 4 个地址项是直接地址索引，2 个地址项是一级间接地址索引，1 个地址项是二级间接地址索引，每个地址项大小为 4B，若磁盘索引块和磁盘数据块大小均为 256B，则可表示的单个文件最大长度是（）。</p>
<p>A. 33KB</p>
<p>B. 519KB</p>
<p>C. 1057KB</p>
<p>D. 1651KB</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>C</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>每个磁盘索引块和磁盘数据块大小均为 256B，每个磁盘索引块有 256/4=64 个地址项。因此，4 个直接地址索引指向的数据块大小为 4×256B；2 个一级间接索引包含的直接地址索引数为 2×(256/4)，即其指向的数据块大小为 2×(256/4)×256B。1 个二级间接索引所包含的直接地址索引数为 (256/4)×(256/4)，即其所指向的数据块大小为 (256/4)×(256/4)×256B。即 7 个地址项所指向的数据块总大小为 4×256+2×(256/4)×256+(256/4)×(256/4)×256=1082368B=1057KB。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 29 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：磁盘调度-SCAN（电梯调度）</span>
</div>
<div class="exam-stem"><p>假设磁头当前位于第 105 道，正在向磁道序号增加的方向移动。现有一个磁道访问请求序列为 35，45，12，68，110，180，170，195，采用 SCAN 调度（电梯调度）算法得到的磁道访问序列是（）。</p>
<p>A. 110,170,180,195,68,45,35,12</p>
<p>B. 110,68,45,35,12,170,180,195</p>
<p>C. 110,170,180,195,12,35,45,68</p>
<p>D. 12,35,45,68,110,170,180,195</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>A</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>SCAN 算法类似电梯的工作原理。首先，当磁头从 105 道向序号增加的方向移动时，便会按照从小到大的顺序服务所有大于 105 的磁道号 (110,170,180,195)；往回移动时又会按照从大到小的顺序进行服务 (68, 45,35, 12)。</p></div></div></details>
</div>
<div class="exam">
<div class="exam-head">
<span class="exam-year">2009 统考 · 第 28 题</span>
<span class="chip sc">2 分</span>
<span class="chip">单项选择题</span>
<span class="chip pt">考查点：文件系统-物理结构（索引结构）</span>
</div>
<div class="exam-stem"><p>下列文件物理结构中，适合随机访问且易于文件扩展的是（）。</p>
<p>A. 连续结构</p>
<p>B. 索引结构</p>
<p>C. 链式结构且磁盘块定长</p>
<p>D. 链式结构且磁盘块变长</p></div>
<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans"><b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>B</span></div></div></details>
<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain"><p>文件的物理结构包括连续、链式、索引三种，其中链式结构不能实现随机访问，连续结构的文件不易于扩展。因此随机访问且易于扩展是索引结构的特性。</p></div></div></details>
</div>
</div>"""
