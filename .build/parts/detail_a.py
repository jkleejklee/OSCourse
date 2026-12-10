# -*- coding: utf-8 -*-
"""第一章 ch1-1 / ch1-2 / ch1-3 详解页正文（HTML 片段）。图均为本地内联 SVG 绘制。"""

BODIES = {}

BODIES["ch1-1"] = r"""
<div class="panel">
<h2 class="sec">操作系统 · 一图解构</h2>

<figure>
<svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="操作系统四大基本特征关系图">
  <defs>
    <marker id="a11" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="b11" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#C25450"/></marker>
  </defs>
  <rect width="860" height="300" fill="#fff"/>
  <text x="430" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">四大基本特征：并发是核心，共享是条件，虚拟与异步以并发为前提</text>

  <rect x="30" y="75" width="225" height="82" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="142" y="104" text-anchor="middle" font-size="15" font-weight="700" fill="#16467A">共享</text>
  <text x="142" y="128" text-anchor="middle" font-size="12" fill="#4A5568">互斥共享 · 同时访问</text>
  <text x="142" y="147" text-anchor="middle" font-size="12" fill="#7A8699">资源供多个并发进程共同使用</text>

  <rect x="350" y="85" width="160" height="70" rx="10" fill="#1F5C99"/>
  <text x="430" y="115" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">并发</text>
  <text x="430" y="139" text-anchor="middle" font-size="12" fill="#CFE2F3">最基本的特征</text>

  <rect x="605" y="75" width="225" height="82" rx="10" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="2"/>
  <text x="717" y="104" text-anchor="middle" font-size="15" font-weight="700" fill="#2E6E43">虚拟</text>
  <text x="717" y="128" text-anchor="middle" font-size="12" fill="#4A5568">时分复用 · 空分复用</text>
  <text x="717" y="147" text-anchor="middle" font-size="12" fill="#7A8699">一个物理实体映射为多个逻辑实体</text>

  <rect x="350" y="215" width="160" height="60" rx="10" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/>
  <text x="430" y="242" text-anchor="middle" font-size="15" font-weight="700" fill="#A96A17">异步</text>
  <text x="430" y="263" text-anchor="middle" font-size="12" fill="#7A8699">推进速度不可预知</text>

  <path d="M255 110 L345 118" stroke="#1F5C99" stroke-width="2" marker-end="url(#a11)" fill="none"/>
  <path d="M350 133 L260 143" stroke="#C25450" stroke-width="2" marker-end="url(#b11)" fill="none"/>
  <path d="M515 117 L600 117" stroke="#1F5C99" stroke-width="2" marker-end="url(#a11)" fill="none"/>
  <path d="M430 160 L430 210" stroke="#1F5C99" stroke-width="2" marker-end="url(#a11)" fill="none"/>
  <text x="300" y="180" text-anchor="middle" font-size="11" fill="#7A8699">互为存在条件</text>
  <text x="558" y="105" text-anchor="middle" font-size="11" fill="#7A8699">以并发为前提</text>
  <text x="478" y="193" text-anchor="middle" font-size="11" fill="#7A8699">以并发为前提</text>
</svg>
<figcaption>四大特征关系图：没有并发就无需共享，虚拟与异步都是在并发基础上产生的</figcaption>
</figure>

<div class="def">
  <div class="label">定义</div>
  操作系统是控制和管理计算机硬件与软件资源、合理组织与调度计算机工作流程、方便用户使用的一组程序集合；它是最靠近硬件的一层系统软件，向上为应用程序提供运行环境与接口。
</div>

<div class="grid">
  <div class="card"><h5>并发 <span class="tag">核心特征</span></h5><p>多个程序在<strong>同一时间段</strong>内宏观同时推进、微观交替占用 CPU，单核处理器也能实现。</p></div>
  <div class="card"><h5>共享 <span class="tag g">资源维度</span></h5><p>资源可供多个并发进程共同使用：互斥共享（临界资源）与同时访问（宏观同时、微观交替）。</p></div>
  <div class="card"><h5>虚拟 <span class="tag">复用技术</span></h5><p>时分复用实现虚拟处理机与虚拟设备，空分复用实现虚拟存储，把有限物理资源"变多"。</p></div>
  <div class="card"><h5>异步 <span class="tag r">推进方式</span></h5><p>进程以不可预知的速度向前推进，但环境相同时结果必须可重现，这也是正确性的底线。</p></div>
</div>
</div>

<div class="panel">
<h2 class="sec">五大功能 · 从用户到硬件</h2>

<figure>
<svg viewBox="0 0 860 290" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="操作系统五大功能层次图">
  <defs>
    <marker id="c11" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="290" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">操作系统：向下管理资源，向上提供接口</text>

  <rect x="330" y="42" width="200" height="38" rx="9" fill="#4A5568"/>
  <text x="430" y="67" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">应用程序 / 用户</text>

  <path d="M430 80 L430 100" stroke="#1F5C99" stroke-width="2" fill="none"/>
  <path d="M105 100 L760 100" stroke="#1F5C99" stroke-width="2" fill="none"/>
  <path d="M105 100 L105 116" stroke="#1F5C99" stroke-width="2" marker-end="url(#c11)" fill="none"/>
  <path d="M265 100 L265 116" stroke="#1F5C99" stroke-width="2" marker-end="url(#c11)" fill="none"/>
  <path d="M425 100 L425 116" stroke="#1F5C99" stroke-width="2" marker-end="url(#c11)" fill="none"/>
  <path d="M585 100 L585 116" stroke="#1F5C99" stroke-width="2" marker-end="url(#c11)" fill="none"/>
  <path d="M745 100 L745 116" stroke="#1F5C99" stroke-width="2" marker-end="url(#c11)" fill="none"/>

  <g font-size="13" font-weight="700" text-anchor="middle" fill="#16467A">
    <rect x="35" y="120" width="140" height="62" rx="9" fill="#E8F1F9" stroke="#1F5C99"/>
    <text x="105" y="146">处理机管理</text><text x="105" y="167" font-size="11" font-weight="400" fill="#7A8699">控制 / 同步 / 通信 / 调度</text>
    <rect x="195" y="120" width="140" height="62" rx="9" fill="#E8F1F9" stroke="#1F5C99"/>
    <text x="265" y="146">存储器管理</text><text x="265" y="167" font-size="11" font-weight="400" fill="#7A8699">分配与地址映射</text>
    <rect x="355" y="120" width="140" height="62" rx="9" fill="#E8F1F9" stroke="#1F5C99"/>
    <text x="425" y="146">设备管理</text><text x="425" y="167" font-size="11" font-weight="400" fill="#7A8699">缓冲与驱动</text>
    <rect x="515" y="120" width="140" height="62" rx="9" fill="#E8F1F9" stroke="#1F5C99"/>
    <text x="585" y="146">文件管理</text><text x="585" y="167" font-size="11" font-weight="400" fill="#7A8699">目录与存取保护</text>
    <rect x="675" y="120" width="140" height="62" rx="9" fill="#ECF5EE" stroke="#3E8E5A"/>
    <text x="745" y="146" fill="#2E6E43">用户接口</text><text x="745" y="167" font-size="11" font-weight="400" fill="#7A8699">CLI / JCL / GUI</text>
  </g>

  <path d="M105 182 L105 206" stroke="#1F5C99" stroke-width="2" fill="none"/>
  <path d="M265 182 L265 206" stroke="#1F5C99" stroke-width="2" fill="none"/>
  <path d="M425 182 L425 206" stroke="#1F5C99" stroke-width="2" fill="none"/>
  <path d="M585 182 L585 206" stroke="#1F5C99" stroke-width="2" fill="none"/>
  <path d="M745 182 L745 206" stroke="#1F5C99" stroke-width="2" fill="none"/>
  <path d="M105 206 L745 206" stroke="#1F5C99" stroke-width="2" fill="none"/>
  <path d="M430 206 L430 228" stroke="#1F5C99" stroke-width="2" marker-end="url(#c11)" fill="none"/>

  <rect x="250" y="232" width="360" height="44" rx="9" fill="#1B2430"/>
  <text x="430" y="259" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">计算机硬件：CPU · 内存 · 设备 · 外存</text>
</svg>
<figcaption>五大功能层次图：用户接口面向上层，其余四类功能面向底层资源的管理</figcaption>
</figure>

<div class="note">
  <span class="label">理解线索</span><br>
  并发与共享由<strong>处理机管理</strong>和<strong>存储器管理</strong>直接支撑；虚拟处理机来自处理机调度，虚拟内存来自存储管理；异步则源于中断与调度。程序接口（系统调用）与用户接口并列，用户接口分联机命令 CLI、脱机命令 JCL 与图形 GUI。
</div>
</div>

<div class="panel">
<h2 class="sec">易混点 · 对比小结</h2>
<div class="table-wrap">
<table>
<thead><tr><th>对照</th><th>关键区别</th><th>例子</th></tr></thead>
<tbody>
<tr><td><strong>并发 / 并行</strong></td><td>并发是同一时间段交替推进，单核即可；并行是同一时刻真正同时执行，需多处理单元</td><td>单核上的多任务 / 多核同时跑两个线程</td></tr>
<tr><td><strong>互斥共享 / 同时访问</strong></td><td>互斥共享要求同一时刻只允许一个进程访问；同时访问宏观同时、微观仍可能交替</td><td>打印机 / 磁盘文件的读取</td></tr>
<tr><td><strong>时分复用 / 空分复用</strong></td><td>时分是按时间片轮流使用同一实体；空分是把实体按空间划分给多个对象</td><td>虚拟处理机、虚拟设备 / 虚拟存储</td></tr>
</tbody>
</table>
</div>

<div class="trap">
  <span class="label">易错点</span><br>
  "并发"不等于"并行"：单 CPU 系统通过时间片轮转同样能实现并发，因此并发不要求多个处理机；而并行是物理上的真正同时，必须以多核或多机为前提。另注意异步性并不等于结果不确定——在相同初始环境与输入下，运行结果应可重现。
</div>
<div class="ok">
  <span class="label">要点</span><br>
  并发与共享互为存在条件，是操作系统两个最基本的特征；虚拟、异步建立在并发之上。五大功能中处理机管理与存储器管理是核心，用户接口是操作系统区别于其他系统软件的重要标志。
</div>
</div>
"""

BODIES["ch1-2"] = r"""
<div class="panel">
<h2 class="sec">操作系统的发展 · 一图解构</h2>

<figure>
<svg viewBox="0 0 860 270" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="操作系统发展阶段时间轴">
  <defs>
    <marker id="a12" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="270" fill="#fff"/>
  <text x="430" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">操作系统发展阶段时间轴：矛盾驱动——提高资源利用率与交互能力</text>

  <path d="M50 135 L820 135" stroke="#1F5C99" stroke-width="3" marker-end="url(#a12)" fill="none"/>

  <g text-anchor="middle">
    <circle cx="88" cy="135" r="8" fill="#C25450"/>
    <a class="hist-a" href="history.html#manual" aria-label="查看手工操作阶段的计算史图片"><text x="88" y="70" font-size="13" font-weight="700" fill="#1B2430">手工操作</text></a>
    <text x="88" y="92" font-size="11" fill="#7A8699">1940 年代</text>
    <text x="88" y="168" font-size="11.5" fill="#4A5568">独占全机</text>
    <text x="88" y="187" font-size="11.5" fill="#7A8699">CPU 等人</text>

    <circle cx="222" cy="135" r="8" fill="#E8A33D"/>
    <a class="hist-a" href="history.html#single-batch" aria-label="查看单道批处理阶段的计算史图片"><text x="222" y="70" font-size="13" font-weight="700" fill="#1B2430">单道批处理</text></a>
    <text x="222" y="92" font-size="11" fill="#7A8699">1950 年代</text>
    <text x="222" y="168" font-size="11.5" fill="#4A5568">成批提交</text>
    <text x="222" y="187" font-size="11.5" fill="#7A8699">内存仅一道</text>

    <circle cx="356" cy="135" r="8" fill="#3E8E5A"/>
    <a class="hist-a" href="history.html#multi-batch" aria-label="查看多道批处理阶段的计算史图片"><text x="356" y="70" font-size="13" font-weight="700" fill="#1B2430">多道批处理</text></a>
    <text x="356" y="92" font-size="11" fill="#7A8699">1960 年代</text>
    <text x="356" y="168" font-size="11.5" fill="#4A5568">多道并发</text>
    <text x="356" y="187" font-size="11.5" fill="#7A8699">利用率高</text>

    <circle cx="490" cy="135" r="8" fill="#1F5C99"/>
    <a class="hist-a" href="history.html#time-sharing" aria-label="查看分时系统阶段的计算史图片"><text x="490" y="70" font-size="13" font-weight="700" fill="#1B2430">分时系统</text></a>
    <text x="490" y="92" font-size="11" fill="#7A8699">1960 年代</text>
    <text x="490" y="168" font-size="11.5" fill="#4A5568">时间片轮转</text>
    <text x="490" y="187" font-size="11.5" fill="#7A8699">交互性强</text>

    <circle cx="624" cy="135" r="8" fill="#16467A"/>
    <a class="hist-a" href="history.html#real-time" aria-label="查看实时系统阶段的计算史图片"><text x="624" y="70" font-size="13" font-weight="700" fill="#1B2430">实时系统</text></a>
    <text x="624" y="92" font-size="11" fill="#7A8699">1970 年代</text>
    <text x="624" y="168" font-size="11.5" fill="#4A5568">及时响应</text>
    <text x="624" y="187" font-size="11.5" fill="#7A8699">时限可靠</text>

    <circle cx="758" cy="135" r="8" fill="#7A8699"/>
    <a class="hist-a" href="history.html#network" aria-label="查看网络与分布式阶段的计算史图片"><text x="758" y="70" font-size="13" font-weight="700" fill="#1B2430">网络 / 分布式</text></a>
    <text x="758" y="92" font-size="11" fill="#7A8699">1980 年代以后</text>
    <text x="758" y="168" font-size="11.5" fill="#4A5568">资源共享</text>
    <text x="758" y="187" font-size="11.5" fill="#7A8699">多机协同</text>
  </g>
  <text x="430" y="235" text-anchor="middle" font-size="12" fill="#7A8699">主线：从"人机矛盾"到"资源利用率"，再到"交互性"与"实时性"和"多机协同"</text>
</svg>
<figcaption>发展阶段时间轴：后一阶段不是简单替代前一阶段，而是在新需求下叠加新能力。<span class="hist-hint">点击阶段名称，查看该年代的计算史图片与背景介绍 →</span></figcaption>
</figure>

<div class="def">
  <div class="label">发展动因</div>
  手工操作阶段 CPU 等待人工装带卡片，效率极低；<strong>批处理</strong>用"脱机输入 + 自动转接"减少人工干预，其中<strong>多道程序设计</strong>让 CPU 与 I/O 重叠工作，是操作系统走向成熟的关键一步；随后为满足"人机交互"产生分时系统，为满足"时限响应"产生实时系统。
</div>

<div class="grid">
  <div class="card"><h5>多道批处理 <span class="tag g">利用率</span></h5><p>内存同时放多道作业，宏观并行、微观交替；吞吐量大，但无交互能力、平均周转时间长。</p></div>
  <div class="card"><h5>分时系统 <span class="tag">交互性</span></h5><p>一台主机连接多个带显示器与键盘的终端，多个用户共享主机资源、以交互方式使用计算机并按时间片轮转，具有多路性、独立性、及时性与交互性。</p></div>
  <div class="card"><h5>实时系统 <span class="tag r">时限</span></h5><p>及时响应外部事件请求，在规定时间内完成处理，并控制所有实时任务协调一致地运行；强调及时性与可靠性，分实时控制与实时信息处理。</p></div>
</div>
</div>

<div class="panel">
<h2 class="sec">关键跨越 · 单道到多道</h2>

<figure>
<svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="单道批处理与多道批处理 CPU 利用率对比时序图">
  <rect width="860" height="300" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">多道程序设计的本质：让 CPU 与 I/O 重叠工作</text>

  <text x="230" y="55" text-anchor="middle" font-size="13" font-weight="700" fill="#C25450">单道批处理：串行，CPU 大量空闲</text>
  <text x="625" y="55" text-anchor="middle" font-size="13" font-weight="700" fill="#3E8E5A">多道批处理：交替，CPU 持续忙碌</text>

  <g font-size="11" text-anchor="middle">
    <rect x="60" y="80" width="70" height="28" fill="#1F5C99"/><text x="95" y="98" fill="#fff">CPU</text>
    <rect x="130" y="80" width="70" height="28" fill="#FFF6E9" stroke="#E8A33D"/><text x="165" y="98" fill="#A96A17">I/O</text>
    <rect x="200" y="80" width="70" height="28" fill="#1F5C99"/><text x="235" y="98" fill="#fff">CPU</text>
    <rect x="270" y="80" width="70" height="28" fill="#FFF6E9" stroke="#E8A33D"/><text x="305" y="98" fill="#A96A17">I/O</text>
    <text x="230" y="126" font-size="11.5" fill="#7A8699">作业 A 的时间线</text>

    <rect x="60" y="150" width="70" height="28" fill="#1F5C99"/><text x="95" y="168" fill="#fff">忙</text>
    <rect x="130" y="150" width="70" height="28" fill="#FBEFEF" stroke="#C25450" stroke-dasharray="4 3"/><text x="165" y="168" fill="#C25450">空闲</text>
    <rect x="200" y="150" width="70" height="28" fill="#1F5C99"/><text x="235" y="168" fill="#fff">忙</text>
    <rect x="270" y="150" width="70" height="28" fill="#FBEFEF" stroke="#C25450" stroke-dasharray="4 3"/><text x="305" y="168" fill="#C25450">空闲</text>
    <text x="230" y="196" font-size="11.5" fill="#C25450">CPU 利用率低</text>

    <rect x="470" y="80" width="70" height="28" fill="#1F5C99"/><text x="505" y="98" fill="#fff">CPU</text>
    <rect x="540" y="80" width="70" height="28" fill="#FFF6E9" stroke="#E8A33D"/><text x="575" y="98" fill="#A96A17">I/O</text>
    <rect x="610" y="80" width="70" height="28" fill="#1F5C99"/><text x="645" y="98" fill="#fff">CPU</text>
    <rect x="680" y="80" width="70" height="28" fill="#FFF6E9" stroke="#E8A33D"/><text x="715" y="98" fill="#A96A17">I/O</text>
    <text x="625" y="126" font-size="11.5" fill="#7A8699">作业 A</text>

    <rect x="470" y="110" width="70" height="28" fill="#FFF6E9" stroke="#E8A33D"/><text x="505" y="128" fill="#A96A17">I/O</text>
    <rect x="540" y="110" width="70" height="28" fill="#3E8E5A"/><text x="575" y="128" fill="#fff">CPU</text>
    <rect x="610" y="110" width="70" height="28" fill="#FFF6E9" stroke="#E8A33D"/><text x="645" y="128" fill="#A96A17">I/O</text>
    <rect x="680" y="110" width="70" height="28" fill="#3E8E5A"/><text x="715" y="128" fill="#fff">CPU</text>
    <text x="625" y="154" font-size="11.5" fill="#7A8699">作业 B</text>

    <rect x="470" y="180" width="280" height="30" fill="#1F5C99"/>
    <text x="610" y="200" fill="#fff">CPU 一直有作业可执行</text>
    <text x="625" y="232" font-size="11.5" fill="#3E8E5A">资源利用率与吞吐量显著提升</text>
  </g>
  <path d="M350 170 L450 170" stroke="#7A8699" stroke-width="2" stroke-dasharray="5 4" fill="none"/>
  <text x="400" y="160" text-anchor="middle" font-size="12" fill="#7A8699">重叠</text>
</svg>
<figcaption>时序对比：单道时作业 I/O 期间 CPU 空闲；多道时用另一道作业填补 CPU 空档</figcaption>
</figure>

<ol class="steps">
  <li><strong>作业提交</strong> —— 用户将作业成批交给系统，存放在外存的后备队列中。</li>
  <li><strong>作业调度</strong> —— 按算法从后备队列选中若干作业，为它们分配内存等资源，调入内存后创建进程。</li>
  <li><strong>并发执行</strong> —— 内存中的多道程序交替占用 CPU；某道作业等待 I/O 时，处理机立即切换给另一道。</li>
  <li><strong>完成回收</strong> —— 作业运行结束后回收资源，再调入新的作业，形成连续的吞吐流。</li>
</ol>
</div>

<div class="panel">
<h2 class="sec">分类对照 · 易错点</h2>
<div class="table-wrap">
<table>
<thead><tr><th>类型</th><th>核心目标</th><th>突出特征</th><th>局限</th></tr></thead>
<tbody>
<tr><td><strong>多道批处理</strong></td><td>提高资源利用率与吞吐量</td><td>多道并发、自动转接</td><td>无交互能力，周转时间长</td></tr>
<tr><td><strong>分时系统</strong></td><td>人机交互、多个用户共享主机</td><td>多路性、独立性、及时性、交互性</td><td>不保证严格时限，不适合硬实时</td></tr>
<tr><td><strong>实时系统</strong></td><td>在规定时限内响应外部事件</td><td>及时性、可靠性，分控制与信息处理</td><td>交互性相对有限，成本较高</td></tr>
<tr><td><strong>网络 / 分布式</strong></td><td>资源共享、通信与协同</td><td>网络OS管理网络资源、实现通信共享；分布式OS统一管理多机</td><td>复杂性与通信开销大</td></tr>
</tbody>
</table>
</div>

<div class="trap">
  <span class="label">易错点</span><br>
  分时的"及时性"与实时的"及时性"口径不同：分时追求的是用户可接受的快速响应（秒级以内、强调交互），实时要求的是在<strong>严格时限</strong>内完成处理（硬实时超时即算失败）。多道批处理追求吞吐量而非响应时间，不能与分时混为一谈。
</div>
<div class="ok">
  <span class="label">要点</span><br>
  多道程序设计的出现使操作系统真正具备"并发"能力，是批处理从单道走向多道的分水岭；分时系统的关键是时间片轮转，实时系统的关键是时限与可靠性。网络操作系统在网络环境下管理控制网络资源、实现通信与共享；分布式操作系统是配置在松耦合多机系统上的公用 OS，强调协同与透明性，嵌入式系统则面向专用设备。
</div>
</div>
"""

BODIES["ch1-3"] = r"""
<div class="panel">
<h2 class="sec">程序运行环境 · 状态切换一图解构</h2>

<figure>
<svg viewBox="0 0 860 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="用户态与内核态切换及三种陷入途径流程图">
  <defs>
    <marker id="a13" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="r13" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#C25450"/></marker>
  </defs>
  <rect width="860" height="330" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">用户态进入内核态的三条途径：中断、异常、系统调用</text>
  <path d="M25 168 L835 168" stroke="#7A8699" stroke-width="1.6" stroke-dasharray="7 5" fill="none"/>
  <text x="38" y="55" font-size="13" font-weight="700" fill="#1F5C99">用户态（目态）：只能执行非特权指令</text>
  <text x="38" y="215" font-size="13" font-weight="700" fill="#C25450">内核态（管态）：可执行全部指令、访问硬件</text>

  <rect x="38" y="78" width="150" height="52" rx="9" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="113" y="110" text-anchor="middle" font-size="13" font-weight="700" fill="#16467A">用户程序</text>

  <path d="M188 104 L240 104" stroke="#1F5C99" stroke-width="2" marker-end="url(#a13)" fill="none"/>
  <path d="M188 104 L385 104" stroke="#1F5C99" stroke-width="2" marker-end="url(#a13)" fill="none"/>
  <path d="M188 104 L530 104" stroke="#1F5C99" stroke-width="2" marker-end="url(#a13)" fill="none"/>

  <g text-anchor="middle" font-size="12" font-weight="700">
    <rect x="245" y="76" width="125" height="56" rx="8" fill="#FFF6E9" stroke="#E8A33D"/>
    <text x="307" y="99" fill="#A96A17">中断（外中断）</text>
    <text x="307" y="119" font-size="11" font-weight="400" fill="#7A8699">时钟 / I/O，异步</text>

    <rect x="390" y="76" width="120" height="56" rx="8" fill="#FBEFEF" stroke="#C25450"/>
    <text x="450" y="99" fill="#C25450">异常（内中断）</text>
    <text x="450" y="119" font-size="11" font-weight="400" fill="#7A8699">缺页 / 除零，同步</text>

    <rect x="535" y="76" width="130" height="56" rx="8" fill="#ECF5EE" stroke="#3E8E5A"/>
    <text x="600" y="99" fill="#2E6E43">系统调用</text>
    <text x="600" y="119" font-size="11" font-weight="400" fill="#7A8699">访管指令 trap，主动</text>
  </g>

  <path d="M307 136 L307 222" stroke="#1F5C99" stroke-width="2" marker-end="url(#a13)" fill="none"/>
  <path d="M450 136 L450 222" stroke="#1F5C99" stroke-width="2" marker-end="url(#a13)" fill="none"/>
  <path d="M600 136 L600 222" stroke="#1F5C99" stroke-width="2" marker-end="url(#a13)" fill="none"/>

  <g text-anchor="middle" font-size="12.5" font-weight="700" fill="#fff">
    <rect x="245" y="226" width="125" height="48" rx="8" fill="#1F5C99"/><text x="307" y="255">中断处理程序</text>
    <rect x="390" y="226" width="120" height="48" rx="8" fill="#1F5C99"/><text x="450" y="255">异常处理程序</text>
    <rect x="535" y="226" width="130" height="48" rx="8" fill="#1F5C99"/><text x="600" y="255">系统调用入口</text>
  </g>

  <path d="M307 278 L307 294" stroke="#7A8699" stroke-width="2" fill="none"/>
  <path d="M450 278 L450 294" stroke="#7A8699" stroke-width="2" fill="none"/>
  <path d="M600 278 L600 294" stroke="#7A8699" stroke-width="2" fill="none"/>
  <path d="M307 294 L600 294" stroke="#7A8699" stroke-width="2" fill="none"/>
  <rect x="285" y="298" width="340" height="26" rx="7" fill="#1B2430"/>
  <text x="455" y="316" text-anchor="middle" font-size="11.5" fill="#fff">内核统一处理 → 调度 → 准备返回用户态</text>

  <path d="M625 311 L810 311 L810 64 L113 64 L113 76" stroke="#C25450" stroke-width="2" marker-end="url(#r13)" fill="none"/>
  <text x="735" y="303" text-anchor="middle" font-size="11.5" fill="#C25450">中断返回 / sysret（恢复现场）</text>
</svg>
<figcaption>态切换流程图：三条陷入途径都由硬件保存现场并切换到内核态，处理完成后返回断点</figcaption>
</figure>

<div class="def">
  <div class="label">系统调用</div>
  系统调用是应用程序请求 OS 内核完成某功能时的一种过程调用，也是用户与内核的接口：用户执行访管指令（trap / 软中断）主动陷入内核态，由内核代为执行相应服务例程，完成后返回用户态。它与一般过程调用的区别在于运行状态、状态转换、返回问题与嵌套调用。
</div>

<div class="grid">
  <div class="card"><h5>中断 <span class="tag">异步</span></h5><p>来自 CPU 外部、与当前指令无关，可在两条指令之间发生。如时钟中断、I/O 完成中断。</p></div>
  <div class="card"><h5>异常 <span class="tag r">同步</span></h5><p>由当前指令执行引起，与指令一一对应。如缺页、越界、除零、溢出，以及访管指令（trap）。</p></div>
  <div class="card"><h5>系统调用 <span class="tag g">主动陷入</span></h5><p>用户在程序中通过访管指令主动请求内核服务；普通函数调用不会发生态切换。</p></div>
  <div class="card"><h5>特权指令 <span class="tag">内核态专属</span></h5><p>特权指令在内核态运行，不仅能访问用户空间，还能访问系统空间；如修改 PSW、关中断、启动 I/O、启动外部设备、设置系统时钟、管中断、切换执行状态、设置内存映射等，用户态执行会触发异常。</p></div>
</div>
</div>

<div class="panel">
<h2 class="sec">链接、装入与内存映像</h2>

<figure>
<svg viewBox="0 0 860 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="程序链接与装入过程流程图">
  <defs>
    <marker id="d13" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="250" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">从源程序到进程地址空间：编译 → 链接 → 装入</text>

  <g text-anchor="middle" font-size="13" font-weight="700">
    <rect x="25" y="58" width="130" height="56" rx="9" fill="#E8F1F9" stroke="#1F5C99"/><text x="90" y="91" fill="#16467A">源程序</text>
    <rect x="225" y="58" width="130" height="56" rx="9" fill="#E8F1F9" stroke="#1F5C99"/><text x="290" y="91" fill="#16467A">目标模块</text>
    <rect x="425" y="58" width="130" height="56" rx="9" fill="#ECF5EE" stroke="#3E8E5A"/><text x="490" y="91" fill="#2E6E43">装入模块</text>
    <rect x="625" y="58" width="200" height="56" rx="9" fill="#1F5C99"/><text x="725" y="91" fill="#fff">进程地址空间（内存）</text>
  </g>
  <g font-size="11.5" text-anchor="middle" fill="#7A8699">
    <path d="M155 86 L220 86" stroke="#1F5C99" stroke-width="2" marker-end="url(#d13)" fill="none"/><text x="187" y="76">编译</text>
    <path d="M355 86 L420 86" stroke="#1F5C99" stroke-width="2" marker-end="url(#d13)" fill="none"/><text x="387" y="76">链接</text>
    <path d="M555 86 L620 86" stroke="#1F5C99" stroke-width="2" marker-end="url(#d13)" fill="none"/><text x="587" y="76">装入</text>
  </g>

  <rect x="25" y="155" width="380" height="76" rx="9" fill="#FFF6E9" stroke="#E8A33D"/>
  <text x="215" y="180" text-anchor="middle" font-size="13" font-weight="700" fill="#A96A17">链接的三种方式</text>
  <text x="215" y="202" text-anchor="middle" font-size="11.5" fill="#4A5568">静态链接　｜　装入时动态链接</text>
  <text x="215" y="221" text-anchor="middle" font-size="11.5" fill="#4A5568">运行时动态链接（便于共享与更新）</text>

  <rect x="445" y="155" width="380" height="76" rx="9" fill="#E8F1F9" stroke="#1F5C99"/>
  <text x="635" y="180" text-anchor="middle" font-size="13" font-weight="700" fill="#16467A">装入的三种方式</text>
  <text x="635" y="202" text-anchor="middle" font-size="11.5" fill="#4A5568">绝对装入　｜　可重定位装入（静态重定位）</text>
  <text x="635" y="221" text-anchor="middle" font-size="11.5" fill="#4A5568">动态运行时装入（动态重定位，可移动）</text>
</svg>
<figcaption>链接解决"模块拼接"，装入解决"地址映射"；动态方式把工作推迟到装入或运行时</figcaption>
</figure>

<figure>
<svg viewBox="0 0 860 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="进程运行时内存映像与地址空间布局图">
  <defs>
    <marker id="e13" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#C25450"/></marker>
    <marker id="f13" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#E8A33D"/></marker>
  </defs>
  <rect width="860" height="340" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">进程地址空间布局（低地址 → 高地址）</text>
  <text x="160" y="52" text-anchor="middle" font-size="12" fill="#7A8699">高地址</text>
  <text x="160" y="330" text-anchor="middle" font-size="12" fill="#7A8699">低地址</text>
  <path d="M160 60 L160 318" stroke="#7A8699" stroke-width="1.5" marker-end="url(#e13)" fill="none"/>

  <rect x="195" y="44" width="270" height="26" rx="5" fill="#4A5568"/>
  <text x="330" y="62" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">内核空间（用户态不可直接访问）</text>

  <rect x="195" y="74" width="270" height="44" rx="5" fill="#FBEFEF" stroke="#C25450"/>
  <text x="330" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#C25450">栈 stack</text>
  <path d="M240 84 L240 108" stroke="#C25450" stroke-width="2" marker-end="url(#e13)" fill="none"/>

  <rect x="195" y="120" width="270" height="34" rx="5" fill="#E8F1F9" stroke="#1F5C99"/>
  <text x="330" y="142" text-anchor="middle" font-size="12.5" font-weight="700" fill="#16467A">共享库 / mmap 映射区</text>

  <rect x="195" y="156" width="270" height="48" rx="5" fill="#FFF6E9" stroke="#E8A33D"/>
  <text x="330" y="177" text-anchor="middle" font-size="13" font-weight="700" fill="#A96A17">堆 heap</text>
  <path d="M240 198 L240 176" stroke="#E8A33D" stroke-width="2" marker-end="url(#f13)" fill="none"/>

  <rect x="195" y="206" width="270" height="32" rx="5" fill="#ECF5EE" stroke="#3E8E5A"/>
  <text x="330" y="227" text-anchor="middle" font-size="12.5" font-weight="700" fill="#2E6E43">BSS 未初始化数据段</text>

  <rect x="195" y="240" width="270" height="32" rx="5" fill="#ECF5EE" stroke="#3E8E5A"/>
  <text x="330" y="261" text-anchor="middle" font-size="12.5" font-weight="700" fill="#2E6E43">初始化数据段 .data</text>

  <rect x="195" y="274" width="270" height="42" rx="5" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="330" y="300" text-anchor="middle" font-size="13" font-weight="700" fill="#16467A">代码段 .text（只读、可共享）</text>

  <g font-size="11.5" fill="#4A5568">
    <text x="490" y="61">内核映射，用户程序不可见</text>
    <text x="490" y="101">局部变量、函数栈帧；向低地址增长</text>
    <text x="490" y="141">动态链接的共享库与文件映射</text>
    <text x="490" y="183">malloc / new 动态分配；向高地址增长</text>
    <text x="490" y="227">未初始化的全局 / 静态变量，运行时清零</text>
    <text x="490" y="261">已初始化的全局 / 静态变量</text>
    <text x="490" y="300">程序指令，只读且可被多个进程共享</text>
  </g>
</svg>
<figcaption>内存映像：代码段在低地址，堆向上增长、栈向下增长，两者之间为可动态扩展的空闲区</figcaption>
</figure>
</div>

<div class="panel">
<h2 class="sec">对比 · 易错点</h2>
<div class="table-wrap">
<table>
<thead><tr><th>类别</th><th>来源</th><th>触发方式</th><th>典型例子</th></tr></thead>
<tbody>
<tr><td><strong>中断（外中断）</strong></td><td>CPU 外部，与当前指令无关</td><td>异步，可在指令之间发生</td><td>时钟中断、I/O 中断、外部信号</td></tr>
<tr><td><strong>异常（内中断）</strong></td><td>当前指令执行引起</td><td>同步，与指令一一对应</td><td>缺页、越界、除零、溢出、访管指令 trap</td></tr>
</tbody>
</table>
</div>
<div class="table-wrap">
<table>
<thead><tr><th>环节</th><th>方式</th><th>关键特征</th></tr></thead>
<tbody>
<tr><td rowspan="3"><strong>链接</strong></td><td>静态链接</td><td>运行前拼成完整装入模块，之后不再拆开</td></tr>
<tr><td>装入时动态链接</td><td>边装入边链接，便于修改与共享</td></tr>
<tr><td>运行时动态链接</td><td>用到某模块时才链接，节省内存、便于更新</td></tr>
<tr><td rowspan="3"><strong>装入</strong></td><td>绝对装入</td><td>编译时地址已确定，只能装入指定位置</td></tr>
<tr><td>可重定位装入</td><td>装入时一次性完成地址转换，运行时不能移动</td></tr>
<tr><td>动态运行时装入</td><td>运行时借重定位寄存器转换，程序可在内存中移动</td></tr>
</tbody>
</table>
</div>

<div class="trap">
  <span class="label">易错点</span><br>
  访管指令（trap）从"来源"看属于<strong>内中断（异常）</strong>，因为由当前指令主动引起；但从"目的"看它是用户请求系统调用的手段。不要把它归为外中断。另一个常见混淆是：中断处理过程中通常要关中断保护现场，是否允许中断嵌套取决于中断优先级与系统实现，不能一概而论。
</div>
<div class="ok">
  <span class="label">要点</span><br>
  用户态到内核态只有三条途径：中断、异常、系统调用；返回则通过中断返回指令恢复现场。中断处理的基本流程是：保存现场 → 转入处理程序 → 处理 → 恢复现场 → 返回断点。链接解决模块拼接，装入解决逻辑地址到物理地址的映射，动态重定位是虚拟内存实现的基础。
</div>
</div>
"""
