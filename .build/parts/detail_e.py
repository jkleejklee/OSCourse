# -*- coding: utf-8 -*-
"""第五章详解页正文（HTML 片段）。图均为本地内联 SVG 绘制。"""

BODIES = {}

BODIES["ch5-1"] = r"""
<div class="panel">
<h2 class="sec">I/O 基础 · 一图解构</h2>

<figure>
<svg viewBox="0 0 860 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="CPU 通过 I/O 接口的端口与设备交换信息">
  <defs>
    <marker id="a1" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="a2" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#3E8E5A"/></marker>
  </defs>
  <rect width="860" height="250" fill="#fff"/>
  <text x="430" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">CPU 通过读写端口与设备控制器交换信息</text>
  <rect x="30" y="95" width="150" height="70" rx="10" fill="#1F5C99"/>
  <text x="105" y="124" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">CPU</text>
  <text x="105" y="146" text-anchor="middle" font-size="11.5" fill="#CFE2F3">地址 / 数据 / 控制总线</text>
  <path d="M182 130 L296 130" stroke="#1F5C99" stroke-width="2" marker-end="url(#a1)" fill="none"/>
  <text x="238" y="122" text-anchor="middle" font-size="11.5" fill="#1F5C99">读写端口</text>
  <rect x="300" y="62" width="256" height="136" rx="12" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="428" y="88" text-anchor="middle" font-size="14" font-weight="700" fill="#16467A">I/O 接口（设备控制器）</text>
  <g font-size="12" font-weight="700" fill="#fff" text-anchor="middle">
    <rect x="316" y="104" width="70" height="44" rx="7" fill="#1F5C99"/><text x="351" y="131">数据寄存器</text>
    <rect x="393" y="104" width="70" height="44" rx="7" fill="#C25450"/><text x="428" y="131">状态寄存器</text>
    <rect x="470" y="104" width="70" height="44" rx="7" fill="#3E8E5A"/><text x="505" y="131">控制寄存器</text>
  </g>
  <text x="428" y="177" text-anchor="middle" font-size="12" fill="#4A5568">地址译码 · 数据缓冲 · 命令解释</text>
  <path d="M558 130 L646 130" stroke="#3E8E5A" stroke-width="2" marker-end="url(#a2)" fill="none"/>
  <path d="M646 172 L558 172" stroke="#C25450" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#a1)" fill="none"/>
  <text x="602" y="122" text-anchor="middle" font-size="11" fill="#3E8E5A">命令 / 数据</text>
  <text x="602" y="192" text-anchor="middle" font-size="11" fill="#C25450">状态</text>
  <rect x="650" y="95" width="180" height="70" rx="10" fill="#3E8E5A"/>
  <text x="740" y="124" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">I/O 设备</text>
  <text x="740" y="146" text-anchor="middle" font-size="11.5" fill="#D7EFDE">磁盘 / 键盘 / 打印机</text>
  <text x="430" y="230" text-anchor="middle" font-size="12" fill="#7A8699">端口 = 寄存器地址；CPU 只能通过这些寄存器间接控制设备</text>
</svg>
<figcaption>I/O 接口与端口：数据、状态、控制三类寄存器是 CPU 与设备之间唯一的通道</figcaption>
</figure>

<div class="grid">
  <div class="card"><h5>块设备 <span class="tag">可寻址</span></h5><p>以<strong>数据块</strong>为单位交换，每块可独立寻址，如磁盘、SSD。支持随机访问，常作为文件系统的载体。</p></div>
  <div class="card"><h5>字符设备 <span class="tag g">流式</span></h5><p>以<strong>字节流</strong>为单位顺序存取，不可寻址，如键盘、鼠标、串口。通常按中断方式逐字节收发。</p></div>
  <div class="card"><h5>按共享属性 <span class="tag r">分配依据</span></h5><p>独占设备（打印机）、共享设备（磁盘）、虚拟设备（SPOOLing 改造后的打印机）。</p></div>
</div>

<div class="def">
  <div class="label">I/O 接口</div>
  又称设备控制器，是 CPU 与外设之间的<strong>中间电路</strong>。CPU 通过<strong>端口</strong>（数据 / 状态 / 控制寄存器）向它发命令、传数据、查状态，由它再去驱动具体设备，从而屏蔽设备细节。
</div>
</div>

<div class="panel">
<h2 class="sec">四种 I/O 控制方式</h2>

<figure>
<svg viewBox="0 0 860 400" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="程序轮询 中断驱动 DMA 通道四种控制方式中 CPU 参与程度对比">
  <defs>
    <marker id="b1" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="400" fill="#fff"/>
  <text x="430" y="25" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">四种控制方式：CPU 介入越来越少，传输粒度越来越大</text>
  <g font-size="13.5" font-weight="700" fill="#fff" text-anchor="middle">
    <rect x="24" y="46" width="140" height="70" rx="9" fill="#C25450"/><text x="94" y="76">程序轮询</text><text x="94" y="98" font-size="11">程序直接控制</text>
    <rect x="24" y="134" width="140" height="70" rx="9" fill="#E8A33D"/><text x="94" y="164">中断驱动</text><text x="94" y="186" font-size="11">中断方式</text>
    <rect x="24" y="222" width="140" height="70" rx="9" fill="#1F5C99"/><text x="94" y="252">DMA 方式</text><text x="94" y="274" font-size="11">直接内存存取</text>
    <rect x="24" y="310" width="140" height="70" rx="9" fill="#3E8E5A"/><text x="94" y="340">通道方式</text><text x="94" y="362" font-size="11">I/O 处理机</text>
  </g>
  <g font-size="12.5" font-weight="700" fill="#fff" text-anchor="middle">
    <rect x="198" y="62" width="82" height="38" rx="7" fill="#16467A"/><text x="239" y="87">CPU</text>
    <rect x="352" y="62" width="82" height="38" rx="7" fill="#7A8699"/><text x="393" y="87">设备</text>
    <rect x="198" y="150" width="82" height="38" rx="7" fill="#16467A"/><text x="239" y="175">CPU</text>
    <rect x="352" y="150" width="82" height="38" rx="7" fill="#7A8699"/><text x="393" y="175">设备</text>
    <rect x="198" y="238" width="82" height="38" rx="7" fill="#16467A"/><text x="239" y="263">CPU</text>
    <rect x="352" y="238" width="82" height="38" rx="7" fill="#7A8699"/><text x="393" y="263">设备</text>
    <rect x="198" y="326" width="82" height="38" rx="7" fill="#16467A"/><text x="239" y="351">CPU</text>
    <rect x="352" y="326" width="82" height="38" rx="7" fill="#7A8699"/><text x="393" y="351">设备</text>
  </g>
  <g stroke="#1F5C99" stroke-width="2" marker-end="url(#b1)" fill="none">
    <path d="M282 81 L348 81"/><path d="M282 169 L348 169"/><path d="M282 257 L348 257"/><path d="M282 345 L348 345"/>
  </g>
  <g font-size="12" fill="#4A5568">
    <text x="456" y="70" font-weight="700" fill="#C25450">逐字节 · CPU 主动反复查询状态</text>
    <text x="456" y="94">CPU 忙等，与设备串行，利用率最低</text>
    <text x="456" y="158" font-weight="700" fill="#A96A17">逐字节 · 就绪才发中断</text>
    <text x="456" y="182">CPU 与设备可并行；每字节一次中断，开销仍大</text>
    <text x="456" y="246" font-weight="700" fill="#1F5C99">整块 · DMA 控制器直接访存</text>
    <text x="456" y="270">仅在整块传输开始 / 结束时中断，CPU 负担大减</text>
    <text x="456" y="334" font-weight="700" fill="#2E6E43">一组 · 执行通道程序</text>
    <text x="456" y="358">专用 I/O 处理机管理传输，CPU 几乎不介入，成本最高</text>
  </g>
  <text x="430" y="396" text-anchor="middle" font-size="12" fill="#7A8699">CPU 干预程度：程序轮询 &gt; 中断驱动 &gt; DMA &gt; 通道</text>
</svg>
<figcaption>四种控制方式对比：核心差别在于"谁来完成数据搬运"以及"多久打扰一次 CPU"</figcaption>
</figure>

<ol class="steps">
  <li><strong>程序轮询</strong> —— CPU 反复读状态寄存器，设备未就绪就一直循环等待（忙等），就绪后收发一个字。</li>
  <li><strong>中断驱动</strong> —— CPU 发完命令就去干别的事；设备就绪后主动发中断，CPU 在中断处理程序中传输一个字。</li>
  <li><strong>DMA</strong> —— CPU 只给出内存起始地址与传送字数，DMA 控制器接管总线直接在设备与内存间搬完整块数据，结束才中断一次。</li>
  <li><strong>通道</strong> —— 通道（专用 I/O 处理机）执行通道程序，以一组数据块的读/写及有关控制管理为单位干预，可管理多台设备与多组数据，实现 CPU、通道和 I/O 设备三者并行，CPU 仅发出启动指令。</li>
</ol>

<div class="note">
  <span class="label">中断与 DMA 的关键区别</span><br>
  中断方式下每个数据单位都要经过 CPU（中断处理程序中转）；DMA 方式下数据<strong>不经过 CPU</strong>，由控制器直接在设备与内存间传递，CPU 只在开头和结尾参与。
</div>
</div>

<div class="panel">
<h2 class="sec">I/O 软件层次与阻塞 / 非阻塞</h2>

<figure>
<svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="I_O 软件四个层次与请求下行 完成上行">
  <defs>
    <marker id="c1" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="c2" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#3E8E5A"/></marker>
  </defs>
  <rect width="860" height="300" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">I/O 软件层次：请求自上而下，完成自下而上</text>
  <g font-size="13" font-weight="700" fill="#16467A" text-anchor="middle">
    <rect x="180" y="44" width="500" height="46" rx="8" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/><text x="430" y="73">用户层 I/O 软件（库函数、SPOOLing）</text>
    <rect x="180" y="98" width="500" height="46" rx="8" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/><text x="430" y="127">设备独立软件（命名、保护、缓冲、分配与回收）</text>
    <rect x="180" y="152" width="500" height="46" rx="8" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/><text x="430" y="181">设备驱动程序（解释命令、读写设备寄存器）</text>
    <rect x="180" y="206" width="500" height="46" rx="8" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/><text x="430" y="235">中断处理程序（处理完成中断、唤醒等待进程）</text>
  </g>
  <rect x="180" y="260" width="500" height="28" rx="6" fill="#4A5568"/>
  <text x="430" y="279" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">I/O 硬件 / 设备控制器</text>
  <path d="M120 54 L120 248" stroke="#1F5C99" stroke-width="2" marker-end="url(#c1)" fill="none"/>
  <path d="M742 248 L742 54" stroke="#3E8E5A" stroke-width="2" marker-end="url(#c2)" fill="none"/>
  <text x="120" y="40" text-anchor="middle" font-size="12" font-weight="700" fill="#1F5C99">请求 ↓</text>
  <text x="742" y="40" text-anchor="middle" font-size="12" font-weight="700" fill="#3E8E5A">完成 ↑</text>
</svg>
<figcaption>I/O 软件四层结构：下层为上层提供服务，上层调用下层；设备独立性由中间两层实现</figcaption>
</figure>

<div class="table-wrap">
<table>
<thead><tr><th>层次</th><th>主要职责</th><th>典型内容</th></tr></thead>
<tbody>
<tr><td><strong>用户层 I/O</strong></td><td>向用户提供调用接口</td><td>标准库函数、SPOOLing 系统</td></tr>
<tr><td><strong>设备独立软件</strong></td><td>与设备无关的通用管理</td><td>设备命名与保护、缓冲管理、分配与回收</td></tr>
<tr><td><strong>设备驱动程序</strong></td><td>把抽象请求转为设备命令</td><td>设置寄存器、启动设备、响应中断</td></tr>
<tr><td><strong>中断处理程序</strong></td><td>响应设备完成信号</td><td>读状态、唤醒阻塞进程</td></tr>
</tbody>
</table>
</div>

<div class="grid">
  <div class="card"><h5>阻塞 I/O <span class="tag">常见</span></h5><p>发起调用后进程<strong>阻塞等待</strong>数据传输完成，完成后才继续执行。编程简单，但等待期间不能做别的事。</p></div>
  <div class="card"><h5>非阻塞 I/O <span class="tag g">高并发</span></h5><p>调用<strong>立即返回</strong>（数据未就绪时返回"稍后再试"），进程可继续做其他工作，随后再查询或使用就绪通知。</p></div>
</div>

<div class="trap">
  <span class="label">易错点</span><br>
  "中断驱动"和"DMA"都需要中断，但中断的<strong>频率与数据搬运者</strong>不同：前者每传一个字就中断且数据经 CPU；后者整块传完才中断且数据不经 CPU。通道仍属于硬件控制方式，不要把它和"通道 = 软件通信机制"混淆。
</div>
</div>
"""

BODIES["ch5-2"] = r"""
<div class="panel">
<h2 class="sec">缓冲区管理 · 一图解构</h2>

<figure>
<svg viewBox="0 0 860 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="单缓冲 双缓冲 循环缓冲 缓冲池四种缓冲方式示意">
  <defs>
    <marker id="d1" markerWidth="8" markerHeight="8" refX="6" refY="2.5" orient="auto"><path d="M0,0 L6,2.5 L0,5 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="340" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">四种缓冲组织方式</text>
  <g fill="none" stroke="#E2E7EE" stroke-width="1.5">
    <rect x="18" y="40" width="404" height="136" rx="10"/><rect x="438" y="40" width="404" height="136" rx="10"/>
    <rect x="18" y="188" width="404" height="136" rx="10"/><rect x="438" y="188" width="404" height="136" rx="10"/>
  </g>
  <g font-size="13.5" font-weight="700" fill="#16467A">
    <text x="34" y="64">① 单缓冲</text><text x="454" y="64">② 双缓冲</text>
    <text x="34" y="212">③ 循环缓冲</text><text x="454" y="212">④ 缓冲池</text>
  </g>
  <g font-size="11.5" font-weight="700" fill="#fff" text-anchor="middle">
    <rect x="34" y="100" width="62" height="34" rx="6" fill="#7A8699"/><text x="65" y="122">设备</text>
    <rect x="156" y="96" width="90" height="42" rx="6" fill="#1F5C99"/><text x="201" y="122">缓冲区</text>
    <rect x="318" y="100" width="62" height="34" rx="6" fill="#3E8E5A"/><text x="349" y="122">CPU</text>
    <rect x="454" y="100" width="56" height="34" rx="6" fill="#7A8699"/><text x="482" y="122">设备</text>
    <rect x="556" y="96" width="62" height="42" rx="6" fill="#1F5C99"/><text x="587" y="122">buf1</text>
    <rect x="624" y="96" width="62" height="42" rx="6" fill="#1F5C99"/><text x="655" y="122">buf2</text>
    <rect x="752" y="100" width="56" height="34" rx="6" fill="#3E8E5A"/><text x="780" y="122">CPU</text>
  </g>
  <g stroke="#1F5C99" stroke-width="1.8" marker-end="url(#d1)" fill="none">
    <path d="M98 117 L152 117"/><path d="M248 117 L314 117"/>
    <path d="M512 117 L552 117"/><path d="M688 117 L748 117"/>
  </g>
  <text x="220" y="164" text-anchor="middle" font-size="11.5" fill="#7A8699">只有一块缓冲，设备与 CPU 不能完全并行</text>
  <text x="640" y="164" text-anchor="middle" font-size="11.5" fill="#7A8699">装满一块时另一块可同时被取用，可流水线并行</text>
  <g font-size="11.5" font-weight="700" fill="#fff" text-anchor="middle">
    <rect x="40" y="256" width="52" height="38" rx="5" fill="#1F5C99"/><text x="66" y="280">①</text>
    <rect x="100" y="256" width="52" height="38" rx="5" fill="#1F5C99"/><text x="126" y="280">②</text>
    <rect x="160" y="256" width="52" height="38" rx="5" fill="#1F5C99"/><text x="186" y="280">③</text>
    <rect x="220" y="256" width="52" height="38" rx="5" fill="#E8F1F9" stroke="#1F5C99"/><text x="246" y="280" fill="#1F5C99">in</text>
    <rect x="280" y="256" width="52" height="38" rx="5" fill="#1F5C99"/><text x="306" y="280">④</text>
    <rect x="340" y="256" width="52" height="38" rx="5" fill="#1F5C99"/><text x="366" y="280">⑤</text>
  </g>
  <text x="220" y="312" text-anchor="middle" font-size="11.5" fill="#7A8699">环形组织，in / out 指针推进；适合连续数据流</text>
  <g font-size="11.5" font-weight="700" fill="#fff" text-anchor="middle">
    <rect x="468" y="250" width="108" height="34" rx="5" fill="#3E8E5A"/><text x="522" y="272">空闲缓冲队列</text>
    <rect x="468" y="288" width="108" height="30" rx="5" fill="#C25450"/><text x="522" y="308">输入队列</text>
    <rect x="600" y="250" width="108" height="34" rx="5" fill="#E8A33D"/><text x="654" y="272">输出队列</text>
    <rect x="600" y="288" width="108" height="30" rx="5" fill="#1F5C99"/><text x="654" y="308">缓冲池管理</text>
  </g>
  <text x="640" y="312" text-anchor="middle" font-size="11.5" fill="#7A8699">统一分配与回收，可供多个进程 / 设备共享</text>
</svg>
<figcaption>四种缓冲：从单块的串行，到双缓冲、循环缓冲的并行，再到缓冲池的共享复用</figcaption>
</figure>

<div class="def">
  <div class="label">为什么引入缓冲</div>
  缓和 <strong>CPU 与 I/O 设备速度不匹配</strong>的矛盾；协调数据<strong>粒度</strong>差异（如块与字节）；减少中断频率；提高 CPU 与设备的并行度。
</div>

<div class="table-wrap">
<table>
<thead><tr><th>类型</th><th>结构</th><th>特点</th></tr></thead>
<tbody>
<tr><td><strong>单缓冲</strong></td><td>一个缓冲区</td><td>设备与 CPU 串行工作，实现简单</td></tr>
<tr><td><strong>双缓冲</strong></td><td>两个缓冲区交替使用</td><td>设备与 CPU 可并行，适合双向通信</td></tr>
<tr><td><strong>循环缓冲</strong></td><td>多个缓冲组成环形，in / out 指针</td><td>适合连续、成批的数据流</td></tr>
<tr><td><strong>缓冲池</strong></td><td>空闲 / 输入 / 输出等多队列统一管理</td><td>多进程共享，资源利用率最高</td></tr>
</tbody>
</table>
</div>
</div>

<div class="panel">
<h2 class="sec">SPOOLing（假脱机）原理</h2>

<figure>
<svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="SPOOLing 输入井输出井与预输入缓输出程序工作原理">
  <defs>
    <marker id="e1" markerWidth="8" markerHeight="8" refX="6" refY="2.5" orient="auto"><path d="M0,0 L6,2.5 L0,5 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="300" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">SPOOLing：用磁盘上的井把独占设备改造成虚拟共享设备</text>
  <g font-size="11.5" font-weight="700" fill="#fff" text-anchor="middle">
    <rect x="24" y="56" width="110" height="38" rx="6" fill="#7A8699"/><text x="79" y="80">输入设备</text>
    <rect x="176" y="56" width="120" height="38" rx="6" fill="#3E8E5A"/><text x="236" y="80">预输入程序</text>
    <rect x="396" y="52" width="176" height="46" rx="6" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/><text x="484" y="80" fill="#16467A">输入井（磁盘）</text>
    <rect x="670" y="56" width="150" height="38" rx="6" fill="#1F5C99"/><text x="745" y="80">用户进程</text>
    <rect x="670" y="146" width="150" height="38" rx="6" fill="#1F5C99"/><text x="745" y="170">用户进程</text>
    <rect x="396" y="142" width="176" height="46" rx="6" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/><text x="484" y="170" fill="#A96A17">输出井（磁盘）</text>
    <rect x="176" y="146" width="120" height="38" rx="6" fill="#C25450"/><text x="236" y="170">缓输出程序</text>
    <rect x="24" y="146" width="110" height="38" rx="6" fill="#7A8699"/><text x="79" y="170">打印机</text>
  </g>
  <g stroke="#1F5C99" stroke-width="1.8" marker-end="url(#e1)" fill="none">
    <path d="M136 75 L172 75"/><path d="M298 75 L392 75"/><path d="M574 75 L666 75"/>
    <path d="M666 165 L574 165"/><path d="M392 165 L300 165"/><path d="M172 165 L136 165"/>
  </g>
  <rect x="366" y="226" width="236" height="40" rx="7" fill="#E8F1F9" stroke="#1F5C99"/>
  <text x="484" y="252" text-anchor="middle" font-size="12.5" font-weight="700" fill="#16467A">井管理程序（管理输入井 / 输出井）</text>
  <path d="M440 226 L450 202" stroke="#1F5C99" stroke-width="1.4" stroke-dasharray="4 3" fill="none"/>
  <path d="M530 226 L520 188" stroke="#E8A33D" stroke-width="1.4" stroke-dasharray="4 3" fill="none"/>
  <text x="430" y="290" text-anchor="middle" font-size="12" fill="#7A8699">用户进程只与磁盘上的井打交道，不必直接等待慢速的独占设备</text>
</svg>
<figcaption>SPOOLing 组成：输入井 / 输出井、输入 / 输出缓冲区、输入进程 Sp_i、输出进程 Sp_o 与井管理程序</figcaption>
</figure>

<ol class="steps">
  <li><strong>预输入</strong> —— 输入设备的数据由预输入程序提前读入磁盘的"输入井"，用户进程要数据时直接从井中取。</li>
  <li><strong>井管理</strong> —— 井管理程序负责输入井 / 输出井的组织、分配与读写调度。</li>
  <li><strong>缓输出</strong> —— 用户进程的输出先写入"输出井"即可返回，由缓输出程序在后台慢慢送到打印机等独占设备。</li>
</ol>

<div class="ok">
  <span class="label">要点</span><br>
  SPOOLing 并没有真正把独占设备变成共享设备，而是用<strong>磁盘空间 + 后台进程</strong>模拟出多个"虚拟设备"，使多个用户进程"同时"使用一台物理设备，从而提高设备利用率与系统并发度。
</div>
</div>

<div class="panel">
<h2 class="sec">设备分配与驱动程序接口</h2>

<div class="table-wrap">
<table>
<thead><tr><th>设备类别</th><th>分配策略</th><th>关键数据结构 / 机制</th></tr></thead>
<tbody>
<tr><td><strong>独占设备</strong></td><td>一次只分配给一个进程，用完后回收</td><td>设备控制表 DCT、控制器表 COCT、通道表 CHCT</td></tr>
<tr><td><strong>共享设备</strong></td><td>多进程交替访问，需对请求排队与互斥</td><td>磁盘请求队列、调度算法</td></tr>
<tr><td><strong>虚拟设备</strong></td><td>经 SPOOLing 改造，逻辑上可共享</td><td>输入井 / 输出井、井管理程序</td></tr>
</tbody>
</table>
</div>

<div class="grid">
  <div class="card"><h5>分配原则 <span class="tag">效率与安全</span></h5><p>既要充分发挥设备利用率，又要避免死锁；静态分配不易死锁但利用率低，动态分配利用率高但需防范死锁。</p></div>
  <div class="card"><h5>逻辑设备名 <span class="tag g">设备独立性</span></h5><p>应用程序使用逻辑设备名，由系统映射到具体物理设备。更换设备时无需修改程序，这正是设备独立性的体现。</p></div>
</div>

<div class="def">
  <div class="label">设备驱动程序接口</div>
  设备独立软件通过<strong>统一接口</strong>调用驱动程序（如 <code>open</code> / <code>close</code> / <code>read</code> / <code>write</code> / <code>ioctl</code> 一类操作），驱动程序再把请求翻译成针对具体控制器的命令序列。接口统一使得上层软件与具体设备无关。
</div>

<div class="trap">
  <span class="label">易错点</span><br>
  缓冲是<strong>内存</strong>中的临时存储，井是<strong>外存（磁盘）</strong>上的存储区域，二者位置与作用不同；SPOOLing 依赖外存与大容量缓冲，不能把"缓冲"等同于"SPOOLing"。
</div>
</div>
"""

BODIES["ch5-3"] = r"""
<div class="panel">
<h2 class="sec">磁盘结构与访问时间 · 一图解构</h2>

<figure>
<svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="磁盘盘面磁道扇区磁头结构与访问时间组成">
  <rect width="860" height="300" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">磁盘结构与一次访问的三个时间成分</text>
  <g fill="none" stroke="#1F5C99" stroke-width="2">
    <circle cx="190" cy="160" r="100"/><circle cx="190" cy="160" r="74"/><circle cx="190" cy="160" r="48"/>
  </g>
  <circle cx="190" cy="160" r="12" fill="#16467A"/>
  <path d="M190 160 L190 60 M190 160 L290 160 M190 160 L120 232" stroke="#E8A33D" stroke-width="1.5"/>
  <path d="M322 62 L252 128" stroke="#C25450" stroke-width="5" stroke-linecap="round"/>
  <rect x="248" y="124" width="20" height="14" rx="3" fill="#C25450" transform="rotate(-43 258 131)"/>
  <text x="318" y="50" text-anchor="middle" font-size="12" font-weight="700" fill="#C25450">磁头 arm</text>
  <text x="190" y="285" text-anchor="middle" font-size="12" fill="#4A5568">盘面 · 磁道 · 扇区</text>
  <text x="60" y="52" font-size="11.5" fill="#1F5C99">外圈磁道</text>
  <text x="60" y="250" font-size="11.5" fill="#E8A33D">扇区（扇形块）</text>
  <text x="430" y="56" font-size="14" font-weight="700" fill="#16467A">访问时间 = 寻道时间 + 旋转延迟 + 传输时间</text>
  <rect x="430" y="74" width="400" height="52" rx="8" fill="#FBEFEF" stroke="#C25450"/>
  <text x="448" y="98" font-size="13" font-weight="700" fill="#C25450">① 寻道时间 Ts</text>
  <text x="448" y="118" font-size="11.5" fill="#4A5568">磁头移动到目标磁道，机械运动，耗时最大</text>
  <rect x="430" y="138" width="400" height="52" rx="8" fill="#FFF6E9" stroke="#E8A33D"/>
  <text x="448" y="162" font-size="13" font-weight="700" fill="#A96A17">② 旋转延迟 Tr</text>
  <text x="448" y="182" font-size="11.5" fill="#4A5568">等待目标扇区转到磁头下，平均约半圈</text>
  <rect x="430" y="202" width="400" height="52" rx="8" fill="#ECF5EE" stroke="#3E8E5A"/>
  <text x="448" y="226" font-size="13" font-weight="700" fill="#2E6E43">③ 传输时间 Tt</text>
  <text x="448" y="246" font-size="11.5" fill="#4A5568">读写数据本身，与字节数成正比，相对较短</text>
</svg>
<figcaption>磁盘为机械装置：寻道与旋转是主要开销，磁盘调度算法优化的重点就是寻道时间</figcaption>
</figure>

<div class="def">
  <div class="label">磁盘访问时间</div>
  <code>Ta = Ts + Tr + Tt</code>。<strong>寻道时间</strong>与<strong>旋转延迟</strong>都是机械运动，远大于传输时间；因此磁盘调度主要研究如何减少磁头的移动距离。
</div>
</div>

<div class="panel">
<h2 class="sec">磁盘调度算法 · 磁头轨迹</h2>

<figure>
<svg viewBox="0 0 860 360" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="SCAN 与 C_SCAN 磁盘调度磁头移动轨迹对比">
  <defs>
    <marker id="f1" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="f2" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#C25450"/></marker>
  </defs>
  <rect width="860" height="360" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">磁头当前在 100 号磁道，请求：30 / 60 / 90 / 130 / 170 / 190 / 200</text>
  <text x="30" y="100" font-size="13" font-weight="700" fill="#1F5C99">SCAN</text>
  <line x1="100" y1="100" x2="760" y2="100" stroke="#E2E7EE" stroke-width="2"/>
  <g font-size="11" fill="#7A8699" text-anchor="middle">
    <text x="100" y="118">0</text><text x="232" y="118">40</text><text x="364" y="118">80</text><text x="496" y="118">120</text><text x="628" y="118">160</text><text x="760" y="118">200</text>
  </g>
  <g fill="#C25450">
    <circle cx="199" cy="100" r="4"/><circle cx="298" cy="100" r="4"/><circle cx="397" cy="100" r="4"/>
    <circle cx="529" cy="100" r="4"/><circle cx="661" cy="100" r="4"/><circle cx="727" cy="100" r="4"/><circle cx="760" cy="100" r="4"/>
  </g>
  <path d="M430 64 L755 64" stroke="#1F5C99" stroke-width="2.5" marker-end="url(#f1)" fill="none"/>
  <path d="M760 70 L760 130" stroke="#C25450" stroke-width="2" fill="none" stroke-dasharray="4 3"/>
  <path d="M760 138 L203 138" stroke="#C25450" stroke-width="2.5" marker-end="url(#f2)" fill="none"/>
  <text x="600" y="58" font-size="11.5" fill="#1F5C99">先向外侧服务直到 200（到端点）</text>
  <text x="480" y="158" font-size="11.5" fill="#C25450">到头后反向，沿途继续服务到 30</text>
  <text x="30" y="240" font-size="13" font-weight="700" fill="#E8A33D">C-SCAN</text>
  <line x1="100" y1="240" x2="760" y2="240" stroke="#E2E7EE" stroke-width="2"/>
  <g font-size="11" fill="#7A8699" text-anchor="middle">
    <text x="100" y="258">0</text><text x="232" y="258">40</text><text x="364" y="258">80</text><text x="496" y="258">120</text><text x="628" y="258">160</text><text x="760" y="258">200</text>
  </g>
  <g fill="#C25450">
    <circle cx="199" cy="240" r="4"/><circle cx="298" cy="240" r="4"/><circle cx="397" cy="240" r="4"/>
    <circle cx="529" cy="240" r="4"/><circle cx="661" cy="240" r="4"/><circle cx="727" cy="240" r="4"/><circle cx="760" cy="240" r="4"/>
  </g>
  <path d="M430 204 L755 204" stroke="#E8A33D" stroke-width="2.5" marker-end="url(#f1)" fill="none"/>
  <path d="M760 212 L100 212" stroke="#C25450" stroke-width="2" fill="none" stroke-dasharray="5 3" marker-end="url(#f2)"/>
  <path d="M100 278 L403 278" stroke="#E8A33D" stroke-width="2.5" marker-end="url(#f1)" fill="none"/>
  <text x="600" y="198" font-size="11.5" fill="#A96A17">单向服务到 200</text>
  <text x="430" y="230" font-size="11" fill="#C25450">直接回到 0（返回途中不服务）</text>
  <text x="250" y="298" font-size="11.5" fill="#A96A17">再从 0 单向服务到 90</text>
  <text x="430" y="340" text-anchor="middle" font-size="12" fill="#7A8699">LOOK / C-LOOK：不必走到磁盘端点，到该方向上最后一个请求即换向 / 返回</text>
</svg>
<figcaption>SCAN 双向服务、C-SCAN 单向循环服务；后者使各磁道位置的等待时间更均匀</figcaption>
</figure>

<div class="table-wrap">
<table>
<thead><tr><th>算法</th><th>选择策略</th><th>优点</th><th>缺点</th></tr></thead>
<tbody>
<tr><td><strong>FCFS</strong></td><td>按请求到达顺序</td><td>公平、简单</td><td>寻道距离可能很大，平均等待长</td></tr>
<tr><td><strong>SSTF</strong></td><td>选距磁头最近的请求</td><td>每次寻道时间最短，但不保证平均寻道时间最短</td><td>远处请求可能<strong>饥饿</strong></td></tr>
<tr><td><strong>SCAN</strong></td><td>单向移动，到端点反向</td><td>兼顾距离与公平，无饥饿</td><td>刚访问过的磁道等待可能较长</td></tr>
<tr><td><strong>C-SCAN</strong></td><td>单向服务，到头直接回起点</td><td>各位置等待更均匀</td><td>返回空程有额外移动</td></tr>
<tr><td><strong>LOOK / C-LOOK</strong></td><td>只到最远请求即换向 / 返回</td><td>避免走到端点的无效移动</td><td>需维护请求队列边界</td></tr>
</tbody>
</table>
</div>
</div>

<div class="panel">
<h2 class="sec">固态硬盘 SSD 与磨损均衡</h2>

<figure>
<svg viewBox="0 0 860 280" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="FTL 逻辑地址到物理页映射与磨损均衡示意">
  <defs>
    <marker id="g1" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="g2" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#3E8E5A"/></marker>
  </defs>
  <rect width="860" height="280" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">FTL 映射与磨损均衡：把写入分散到擦写次数最少的块</text>
  <rect x="24" y="96" width="146" height="60" rx="9" fill="#1F5C99"/>
  <text x="97" y="122" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">主机写入</text>
  <text x="97" y="144" text-anchor="middle" font-size="11.5" fill="#CFE2F3">逻辑页 LBA = 100</text>
  <path d="M172 126 L238 126" stroke="#1F5C99" stroke-width="2" marker-end="url(#g1)" fill="none"/>
  <rect x="242" y="80" width="184" height="92" rx="9" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="334" y="108" text-anchor="middle" font-size="13" font-weight="700" fill="#16467A">FTL 映射表</text>
  <text x="334" y="132" text-anchor="middle" font-size="11.5" fill="#4A5568">逻辑页 → 物理页</text>
  <text x="334" y="154" text-anchor="middle" font-size="11.5" fill="#4A5568">地址转换 · 坏块管理</text>
  <path d="M428 126 L482 126" stroke="#3E8E5A" stroke-width="2" marker-end="url(#g2)" fill="none"/>
  <text x="455" y="118" text-anchor="middle" font-size="10.5" fill="#3E8E5A">择块写入</text>
  <g font-size="10" text-anchor="middle" fill="#fff">
    <rect x="486" y="66" width="104" height="120" rx="7" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="2"/>
    <text x="538" y="86" fill="#2E6E43" font-size="11.5" font-weight="700">块 A · 擦写 1200</text>
    <rect x="498" y="98" width="36" height="26" rx="3" fill="#7A8699"/><rect x="542" y="98" width="36" height="26" rx="3" fill="#7A8699"/>
    <rect x="498" y="132" width="36" height="26" rx="3" fill="#3E8E5A"/><rect x="542" y="132" width="36" height="26" rx="3" fill="#7A8699"/>
    <rect x="606" y="66" width="104" height="120" rx="7" fill="#fff" stroke="#E2E7EE"/>
    <text x="658" y="86" fill="#4A5568" font-size="11.5" font-weight="700">块 B · 擦写 1210</text>
    <rect x="618" y="98" width="36" height="26" rx="3" fill="#7A8699"/><rect x="662" y="98" width="36" height="26" rx="3" fill="#7A8699"/>
    <rect x="618" y="132" width="36" height="26" rx="3" fill="#7A8699"/><rect x="662" y="132" width="36" height="26" rx="3" fill="#7A8699"/>
    <rect x="726" y="66" width="104" height="120" rx="7" fill="#fff" stroke="#E2E7EE"/>
    <text x="778" y="86" fill="#4A5568" font-size="11.5" font-weight="700">块 C · 擦写 1180</text>
    <rect x="738" y="98" width="36" height="26" rx="3" fill="#7A8699"/><rect x="782" y="98" width="36" height="26" rx="3" fill="#7A8699"/>
    <rect x="738" y="132" width="36" height="26" rx="3" fill="#7A8699"/><rect x="782" y="132" width="36" height="26" rx="3" fill="#7A8699"/>
  </g>
  <text x="538" y="206" text-anchor="middle" font-size="11" fill="#3E8E5A">选中擦写次数最少的块</text>
  <text x="430" y="248" text-anchor="middle" font-size="12" fill="#7A8699">以页为单位读写、以块为单位擦除；写前须先擦块，产生写放大</text>
  <text x="430" y="270" text-anchor="middle" font-size="12" fill="#7A8699">无机械部件：随机访问快、抗震、无寻道与旋转延迟</text>
</svg>
<figcaption>SSD 通过 FTL 映射与磨损均衡，使各闪存块的擦写次数趋于接近，延长寿命</figcaption>
</figure>

<div class="grid">
  <div class="card"><h5>结构差异 <span class="tag">无机械</span></h5><p>SSD 由闪存芯片与控制器构成，没有磁头与盘片旋转，因此<strong>随机访问快、抗震、无寻道延迟</strong>，传统磁盘调度算法对它意义不大。</p></div>
  <div class="card"><h5>擦写特性 <span class="tag r">写放大</span></h5><p>以<strong>页</strong>为单位读写、以<strong>块</strong>为单位擦除，且不能原地覆盖写；写入前需把整块有效页搬走再擦除，产生写放大。</p></div>
</div>

<div class="ok">
  <span class="label">要点</span><br>
  <strong>FTL</strong>（Flash Translation Layer）负责逻辑地址到物理页的映射、坏块管理与垃圾回收；<strong>磨损均衡</strong>（wear leveling）让各块擦写次数尽量接近，避免某些块过早失效。
</div>

<div class="trap">
  <span class="label">易错点</span><br>
  SSD 没有寻道时间与旋转延迟，所以 FCFS / SCAN 这类以"减少磁头移动"为目标的调度并不适用；不要认为 SSD 随机写一定快于随机读——受"先擦后写"限制，随机写通常明显慢于随机读。
</div>
</div>
"""
