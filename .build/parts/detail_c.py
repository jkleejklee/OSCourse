# -*- coding: utf-8 -*-
"""详解页正文数据：ch2-4 死锁、ch3-1 内存管理基础、ch3-2 虚拟内存管理。图均为本地内联 SVG 绘制。"""

BODIES = {}

BODIES["ch2-4"] = r"""
<div class="panel">
<h2 class="sec">死锁 · 一图解构</h2>

<figure>
<svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="死锁四个必要条件关系图">
  <defs>
    <marker id="ar" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="300" fill="#fff"/>
  <text x="430" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">四个必要条件同时成立，才会发生死锁</text>
  <g font-size="13" font-weight="700" text-anchor="middle">
    <rect x="20" y="46" width="190" height="88" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
    <text x="115" y="74" fill="#16467A">① 互斥</text>
    <text x="115" y="100" font-size="12" fill="#4A5568">资源排他使用</text>
    <text x="115" y="120" font-size="11" fill="#7A8699">一般不作为预防突破口</text>

    <rect x="230" y="46" width="190" height="88" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
    <text x="325" y="74" fill="#16467A">② 请求和保持</text>
    <text x="325" y="100" font-size="12" fill="#4A5568">持有资源，又申请新资源</text>
    <text x="325" y="120" font-size="11" fill="#7A8699">破坏：一次性全分配</text>

    <rect x="440" y="46" width="190" height="88" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
    <text x="535" y="74" fill="#16467A">③ 不可抢占</text>
    <text x="535" y="100" font-size="12" fill="#4A5568">只能由持有者主动释放</text>
    <text x="535" y="120" font-size="11" fill="#7A8699">破坏：允许系统抢占</text>

    <rect x="650" y="46" width="190" height="88" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
    <text x="745" y="74" fill="#16467A">④ 循环等待</text>
    <text x="745" y="100" font-size="12" fill="#4A5568">存在进程—资源环路</text>
    <text x="745" y="120" font-size="11" fill="#7A8699">破坏：资源按序申请</text>
  </g>
  <path d="M115 134 L410 178" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <path d="M325 134 L425 178" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <path d="M535 134 L435 178" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <path d="M745 134 L450 178" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <circle cx="430" cy="222" r="44" fill="#C25450"/>
  <text x="430" y="230" text-anchor="middle" font-size="17" font-weight="700" fill="#fff">死锁</text>
  <text x="430" y="286" text-anchor="middle" font-size="12.5" fill="#7A8699">缺一不可 · 破坏任意一个条件即可预防死锁</text>
</svg>
<figcaption>死锁四个必要条件：同时成立才形成死锁，破坏任一即可达到"预防"目的</figcaption>
</figure>

<div class="def">
  <div class="label">定义</div>
  多个进程因互相等待对方已占有的资源，导致都无法继续推进的僵持状态，称为死锁（Deadlock）。
</div>

<div class="grid">
  <div class="card"><h5>互斥 <span class="tag r">固有属性</span></h5><p>资源一次只能被一个进程占用。这是互斥资源的本质，通常不靠破坏它来预防死锁。</p></div>
  <div class="card"><h5>请求和保持 <span class="tag">可破坏</span></h5><p>进程已持有资源又申请新资源。资源一次性分配可破坏此条件。</p></div>
  <div class="card"><h5>不可抢占 <span class="tag">可破坏</span></h5><p>已分配资源不能被强行剥夺。允许抢占可破坏此条件。</p></div>
  <div class="card"><h5>循环等待 <span class="tag g">可破坏</span></h5><p>存在闭合的进程—资源等待环。资源线性编号、按序申请可破坏此条件。</p></div>
</div>
</div>

<div class="panel">
<h2 class="sec">资源分配图与化简</h2>

<figure>
<svg viewBox="0 0 860 280" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="资源分配图循环等待与化简">
  <defs>
    <marker id="arr" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#C25450"/></marker>
    <marker id="arb" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="280" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">资源分配图：P1 与 P2 形成循环等待（死锁）</text>
  <!-- 四个节点 -->
  <rect x="90" y="46" width="130" height="52" rx="9" fill="#1F5C99"/>
  <text x="155" y="78" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">进程 P1</text>
  <rect x="360" y="46" width="130" height="52" rx="9" fill="#E8F1F9" stroke="#16467A" stroke-width="2"/>
  <text x="425" y="78" text-anchor="middle" font-size="13" font-weight="700" fill="#16467A">资源 R2</text>
  <rect x="360" y="170" width="130" height="52" rx="9" fill="#1F5C99"/>
  <text x="425" y="202" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">进程 P2</text>
  <rect x="90" y="170" width="130" height="52" rx="9" fill="#E8F1F9" stroke="#16467A" stroke-width="2"/>
  <text x="155" y="202" text-anchor="middle" font-size="13" font-weight="700" fill="#16467A">资源 R1</text>
  <!-- 资源实例圆点 -->
  <circle cx="425" cy="60" r="4" fill="#C25450"/><text x="437" y="64" font-size="10.5" fill="#7A8699">1个实例</text>
  <circle cx="155" cy="184" r="4" fill="#C25450"/><text x="167" y="188" font-size="10.5" fill="#7A8699">1个实例</text>
  <!-- 环路四条边 -->
  <path d="M220 72 L355 72" stroke="#C25450" stroke-width="2.5" marker-end="url(#arr)" fill="none"/>
  <text x="288" y="64" text-anchor="middle" font-size="11" fill="#C25450">申请边</text>
  <path d="M425 98 L425 165" stroke="#1F5C99" stroke-width="2.5" marker-end="url(#arb)" fill="none"/>
  <text x="468" y="136" font-size="11" fill="#1F5C99">分配边</text>
  <path d="M355 196 L225 196" stroke="#C25450" stroke-width="2.5" marker-end="url(#arr)" fill="none"/>
  <text x="288" y="212" text-anchor="middle" font-size="11" fill="#C25450">申请边</text>
  <path d="M155 165 L155 103" stroke="#1F5C99" stroke-width="2.5" marker-end="url(#arb)" fill="none"/>
  <text x="60" y="136" font-size="11" fill="#1F5C99">分配边</text>
  <text x="288" y="136" text-anchor="middle" font-size="12" fill="#C25450" font-weight="700">循环等待环</text>
  <!-- 化简说明 -->
  <rect x="540" y="46" width="295" height="190" rx="10" fill="#FFF6E9" stroke="#E8A33D"/>
  <text x="555" y="72" font-size="13" font-weight="700" fill="#A96A17">资源分配图化简法</text>
  <text x="555" y="100" font-size="12" fill="#4A5568">① 找请求可被现有资源满足的进程</text>
  <text x="555" y="126" font-size="12" fill="#4A5568">② 该进程能完成 → 消去其所有边</text>
  <text x="555" y="152" font-size="12" fill="#4A5568">③ 释放它占有的资源，继续化简</text>
  <text x="555" y="178" font-size="12" fill="#4A5568">④ 全部可消去 → 无死锁</text>
  <text x="555" y="204" font-size="12" font-weight="700" fill="#C25450">⑤ 无法完全化简 → 存在死锁</text>
  <text x="555" y="228" font-size="11" fill="#7A8699">本图 P1、P2 互相等待，不可化简</text>
</svg>
<figcaption>资源分配图：方框为进程/资源，箭头为申请或分配边；无法化简的环路即死锁</figcaption>
</figure>
</div>

<div class="panel">
<h2 class="sec">死锁处理策略体系</h2>
<div class="grid">
  <div class="card"><h5>预防 <span class="tag r">事前静态</span></h5><p>破坏四个必要条件之一：资源一次性分配、允许抢占、资源按序申请。彻底但资源利用率低。</p></div>
  <div class="card"><h5>避免 <span class="tag">事中动态</span></h5><p>分配前用银行家算法判断是否仍为安全状态，仅当安全才批准。限制少、利用率较高。</p></div>
  <div class="card"><h5>检测 <span class="tag g">事后识别</span></h5><p>允许死锁发生，定期用资源分配图化简等算法找出死锁进程集合。</p></div>
  <div class="card"><h5>解除 <span class="tag g">恢复</span></h5><p>撤销进程、剥夺资源或进程回退，使系统从死锁中恢复。</p></div>
</div>

<h3 class="sub">银行家算法 · 安全序列判定</h3>
<ol class="steps">
  <li><strong>记录状态</strong>：<code>Available</code> 为各类可用资源数，<code>Max</code> 为最大需求，<code>Allocation</code> 为已分配量，<code>Need = Max − Allocation</code>。</li>
  <li><strong>请求审查</strong>：进程提出 <code>Request</code>，须满足 <code>Request ≤ Need</code> 且 <code>Request ≤ Available</code>，否则拒绝。</li>
  <li><strong>试分配</strong>：先假设分配，相应更新 <code>Available</code>、<code>Allocation</code> 与 <code>Need</code>。</li>
  <li><strong>安全性检查</strong>：寻找 <code>Need ≤ Available</code> 的进程，模拟其完成并回收资源，将其加入安全序列，反复进行。</li>
  <li><strong>判定</strong>：所有进程均能进入安全序列则状态安全，正式分配；否则撤销试分配、暂缓本次请求。</li>
</ol>

<div class="note">
  <span class="label">安全状态</span><br>
  若系统能按某种顺序为每个进程分配所需资源并使其全部完成，则处于安全状态，该顺序即安全序列。<strong>安全状态一定无死锁；不安全状态未必已死锁，只是存在进入死锁的风险。</strong>
</div>
</div>

<div class="panel">
<h2 class="sec">辨析与小结</h2>
<div class="table-wrap">
<table>
<thead><tr><th>概念</th><th>本质</th><th>是否形成环路等待</th></tr></thead>
<tbody>
<tr><td><strong>死锁</strong></td><td>多个进程互相等待对方占有的资源，全部阻塞无法推进</td><td>是，构成循环等待环</td></tr>
<tr><td><strong>饥饿</strong></td><td>某进程长期得不到资源或调度机会，被无限期推迟</td><td>未必，只是长期得不到满足</td></tr>
<tr><td><strong>竞争</strong></td><td>多个进程并发争用同一资源，是并发的普遍现象</td><td>否，有先后次序但不形成僵局</td></tr>
</tbody>
</table>
</div>

<div class="trap">
  <span class="label">易错点</span><br>
  ① "互斥"是必要条件，但通常<strong>不能靠破坏互斥来预防</strong>（会破坏资源独占语义）。② 银行家算法属于死锁<strong>避免</strong>，不能检测已经发生的死锁。③ 不安全状态 ≠ 死锁状态，前者只是有风险。
</div>
<div class="ok">
  <span class="label">要点</span><br>
  四条件（互斥、请求和保持、不可抢占、循环等待）刻画死锁；处理强度由强到弱为：预防（静态破坏条件）→ 避免（动态判安全）→ 检测＋解除（允许发生再恢复），资源利用率依次升高、限制依次减少。
</div>
</div>
"""


BODIES["ch3-1"] = r"""
<div class="panel">
<h2 class="sec">地址与重定位 · 一图解构</h2>

<figure>
<svg viewBox="0 0 860 260" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="动态重定位地址转换过程">
  <defs>
    <marker id="ar" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="260" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">动态重定位：运行时由重定位寄存器完成地址转换</text>
  <!-- 逻辑地址空间 -->
  <rect x="30" y="48" width="230" height="172" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="145" y="72" text-anchor="middle" font-size="13" font-weight="700" fill="#16467A">进程逻辑地址空间</text>
  <text x="50" y="100" font-size="12" fill="#4A5568">0x0000　程序代码</text>
  <text x="50" y="126" font-size="12" fill="#4A5568">0x0100　数据区</text>
  <rect x="44" y="138" width="200" height="28" rx="5" fill="#C25450"/>
  <text x="145" y="157" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">LOAD 1, 300（逻辑地址）</text>
  <text x="50" y="194" font-size="12" fill="#4A5568">…</text>
  <text x="145" y="212" text-anchor="middle" font-size="11" fill="#7A8699">程序中的地址都从 0 开始</text>
  <!-- 重定位寄存器 -->
  <rect x="305" y="58" width="240" height="152" rx="10" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/>
  <text x="425" y="84" text-anchor="middle" font-size="13" font-weight="700" fill="#A96A17">重定位（基址）寄存器 BR = 10000</text>
  <text x="425" y="108" text-anchor="middle" font-size="12" fill="#4A5568">界限寄存器 LR = 5000</text>
  <line x1="330" y1="120" x2="520" y2="120" stroke="#E2E7EE"/>
  <text x="425" y="146" text-anchor="middle" font-size="15" font-weight="700" fill="#16467A">300 + 10000 = 10300</text>
  <text x="425" y="172" text-anchor="middle" font-size="12" fill="#4A5568">逻辑地址 + 基址 → 物理地址</text>
  <text x="425" y="194" text-anchor="middle" font-size="11" fill="#C25450">若逻辑地址 &gt; 界限 → 越界中断</text>
  <!-- 物理内存 -->
  <rect x="590" y="48" width="240" height="172" rx="10" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="2"/>
  <text x="710" y="72" text-anchor="middle" font-size="13" font-weight="700" fill="#2E6E43">物理内存</text>
  <rect x="610" y="86" width="200" height="96" rx="6" fill="#fff" stroke="#3E8E5A"/>
  <text x="710" y="106" text-anchor="middle" font-size="11" fill="#7A8699">基址 10000</text>
  <rect x="650" y="116" width="120" height="30" rx="5" fill="#3E8E5A"/>
  <text x="710" y="136" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">LOAD 1, 10300</text>
  <text x="710" y="168" text-anchor="middle" font-size="11" fill="#7A8699">上限 15000</text>
  <text x="710" y="206" text-anchor="middle" font-size="11" fill="#7A8699">程序可在内存中移动</text>
  <path d="M260 152 L300 152" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <path d="M545 152 L585 152" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
</svg>
<figcaption>动态重定位：装入时不修改地址，运行时每次访问才做"基址＋逻辑地址"的转换并做越界检查</figcaption>
</figure>

<div class="def">
  <div class="label">地址与重定位</div>
  <strong>逻辑地址</strong>（虚拟地址）是程序编译链接后形成的相对地址，从 0 开始；<strong>物理地址</strong>是内存实际存储单元的地址；把逻辑地址转换为物理地址的过程称为<strong>重定位</strong>。
</div>

<div class="grid">
  <div class="card"><h5>静态重定位 <span class="tag r">装入时</span></h5><p>在程序装入内存时一次性完成地址变换，之后地址固定。优点无需硬件支持；缺点程序不能在内存中移动。</p></div>
  <div class="card"><h5>动态重定位 <span class="tag g">运行时</span></h5><p>程序装入时保持逻辑地址，每次访问内存时由重定位寄存器（基址寄存器）实时转换。支持程序移动与共享。</p></div>
  <div class="card"><h5>内存保护 <span class="tag">越界检查</span></h5><p>基址寄存器与限长（界限）寄存器配合，检查每个地址是否越界，防止进程越权访问其他进程或系统区。</p></div>
</div>
</div>

<div class="panel">
<h2 class="sec">分页、分段与地址转换</h2>

<figure>
<svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="分页地址转换与页表 TLB 快表">
  <defs>
    <marker id="ar" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="arr" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#C25450"/></marker>
  </defs>
  <rect width="860" height="300" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">分页地址转换：页号查表得页框号，拼接偏移得物理地址</text>
  <!-- 逻辑地址 -->
  <rect x="40" y="48" width="300" height="52" rx="8" fill="#fff" stroke="#1F5C99" stroke-width="2"/>
  <rect x="42" y="50" width="120" height="48" rx="6" fill="#1F5C99"/>
  <text x="102" y="80" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">页号 p = 2</text>
  <rect x="164" y="50" width="174" height="48" rx="6" fill="#3E8E5A"/>
  <text x="251" y="80" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">页内偏移 d = 300</text>
  <text x="190" y="122" text-anchor="middle" font-size="12" fill="#7A8699">逻辑地址（页号 | 页内偏移）</text>
  <!-- TLB -->
  <rect x="380" y="44" width="180" height="116" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="470" y="68" text-anchor="middle" font-size="13" font-weight="700" fill="#16467A">TLB 快表</text>
  <text x="470" y="90" text-anchor="middle" font-size="11" fill="#7A8699">相联存储器，并行查找</text>
  <rect x="400" y="100" width="140" height="28" rx="5" fill="#fff" stroke="#1F5C99"/>
  <text x="470" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#C25450">页 2 → 页框 7（命中）</text>
  <text x="470" y="148" text-anchor="middle" font-size="11" fill="#3E8E5A">命中则无需访存查页表</text>
  <!-- 页表 -->
  <rect x="600" y="44" width="220" height="150" rx="10" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/>
  <text x="710" y="68" text-anchor="middle" font-size="13" font-weight="700" fill="#A96A17">页表（内存中）</text>
  <g font-size="12" fill="#4A5568">
    <text x="640" y="94">页 0 → 页框 5</text>
    <text x="640" y="116">页 1 → 页框 3</text>
    <text x="640" y="138" fill="#C25450" font-weight="700">页 2 → 页框 7</text>
    <text x="640" y="160">页 3 → 页框 1</text>
  </g>
  <text x="710" y="182" text-anchor="middle" font-size="11" fill="#7A8699">未命中 TLB 才查页表</text>
  <!-- 箭头 -->
  <path d="M340 74 L375 92" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <path d="M560 92 L595 110" stroke="#C25450" stroke-width="2" marker-end="url(#arr)" fill="none"/>
  <text x="574" y="98" font-size="10" fill="#C25450">未命中</text>
  <!-- 物理地址 -->
  <rect x="250" y="228" width="360" height="52" rx="8" fill="#fff" stroke="#3E8E5A" stroke-width="2"/>
  <rect x="252" y="230" width="150" height="48" rx="6" fill="#1F5C99"/>
  <text x="327" y="260" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">页框号 7</text>
  <rect x="404" y="230" width="204" height="48" rx="6" fill="#3E8E5A"/>
  <text x="506" y="260" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">页内偏移 300</text>
  <text x="430" y="298" text-anchor="middle" font-size="12" fill="#4A5568">物理地址 = 页框号 × 页长 + 页内偏移；TLB 大幅减少查页表的访存次数</text>
</svg>
<figcaption>分页地址转换与 TLB：快表命中直接用页框号，未命中才访问内存中的页表</figcaption>
</figure>

<figure>
<svg viewBox="0 0 860 290" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="分页分段段页式对比">
  <rect width="860" height="290" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">分页 / 分段 / 段页式 三种地址结构对比</text>
  <!-- 分页 -->
  <rect x="20" y="44" width="260" height="220" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="150" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="#16467A">分页管理</text>
  <rect x="40" y="86" width="100" height="34" rx="5" fill="#1F5C99"/><text x="90" y="108" text-anchor="middle" font-size="12" fill="#fff">页号 p</text>
  <rect x="142" y="86" width="118" height="34" rx="5" fill="#3E8E5A"/><text x="201" y="108" text-anchor="middle" font-size="12" fill="#fff">页内偏移 d</text>
  <text x="40" y="150" font-size="12" fill="#4A5568">• 页大小固定，由系统决定</text>
  <text x="40" y="176" font-size="12" fill="#4A5568">• 对用户透明</text>
  <text x="40" y="202" font-size="12" fill="#4A5568">• 内部碎片（最后一页）</text>
  <text x="40" y="228" font-size="12" fill="#4A5568">• 目的：提高内存利用率</text>
  <!-- 分段 -->
  <rect x="300" y="44" width="260" height="220" rx="10" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="2"/>
  <text x="430" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="#2E6E43">分段管理</text>
  <rect x="320" y="86" width="100" height="34" rx="5" fill="#3E8E5A"/><text x="370" y="108" text-anchor="middle" font-size="12" fill="#fff">段号 s</text>
  <rect x="422" y="86" width="118" height="34" rx="5" fill="#E8A33D"/><text x="481" y="108" text-anchor="middle" font-size="12" fill="#fff">段内偏移 d</text>
  <text x="320" y="150" font-size="12" fill="#4A5568">• 段长不等，按逻辑模块划分</text>
  <text x="320" y="176" font-size="12" fill="#4A5568">• 对用户可见（编程需分段）</text>
  <text x="320" y="202" font-size="12" fill="#4A5568">• 外部碎片</text>
  <text x="320" y="228" font-size="12" fill="#4A5568">• 目的：便于共享、保护、动态增长</text>
  <!-- 段页式 -->
  <rect x="580" y="44" width="260" height="220" rx="10" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/>
  <text x="710" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="#A96A17">段页式管理</text>
  <rect x="594" y="86" width="74" height="34" rx="5" fill="#3E8E5A"/><text x="631" y="108" text-anchor="middle" font-size="11" fill="#fff">段号 s</text>
  <rect x="670" y="86" width="78" height="34" rx="5" fill="#1F5C99"/><text x="709" y="108" text-anchor="middle" font-size="11" fill="#fff">段内页号</text>
  <rect x="750" y="86" width="76" height="34" rx="5" fill="#E8A33D"/><text x="788" y="108" text-anchor="middle" font-size="11" fill="#fff">页内偏移</text>
  <text x="600" y="150" font-size="12" fill="#4A5568">• 先分段，每段再分页</text>
  <text x="600" y="176" font-size="12" fill="#4A5568">• 段表 → 页表 两级映射</text>
  <text x="600" y="202" font-size="12" fill="#4A5568">• 兼具共享便利与低碎片</text>
  <text x="600" y="228" font-size="12" fill="#4A5568">• 地址变换需查两次表</text>
</svg>
<figcaption>分页页大小固定、分段按逻辑模块、段页式两级映射；三者地址结构与碎片特性各异</figcaption>
</figure>

<div class="note">
  <span class="label">关键区别</span><br>
  分页的目的是<strong>提高内存利用率</strong>，由系统划分、对程序员透明，会产生内部碎片；分段把作业地址空间划分为若干段，<strong>每个段定义一组逻辑信息</strong>，按程序逻辑模块划分、对用户可见，会产生外部碎片。段页式把两者结合：先分段以便共享，再分页以消除外部碎片。
</div>
</div>

<div class="panel">
<h2 class="sec">连续分配与碎片</h2>
<div class="table-wrap">
<table>
<thead><tr><th>分配方式</th><th>说明</th><th>主要碎片</th></tr></thead>
<tbody>
<tr><td><strong>单一连续分配</strong></td><td>内存用户区只放一道作业</td><td>内部碎片</td></tr>
<tr><td><strong>固定分区</strong></td><td>预先把内存划分为若干固定大小分区，每区放一道作业</td><td>内部碎片为主</td></tr>
<tr><td><strong>动态分区</strong></td><td>按作业实际需要动态划分分区</td><td>外部碎片，可用紧凑（拼接）消除</td></tr>
<tr><td><strong>伙伴系统</strong></td><td>分区大小取 2 的幂，按对半拆分与相邻合并管理</td><td>内部碎片</td></tr>
</tbody>
</table>
</div>
<div class="note">
  <span class="label">动态分区分配算法</span><br>
  <strong>首次适应</strong>（从头找第一个够用的空闲区）、<strong>循环首次适应</strong>（邻近适应，从上次查找处继续）、<strong>最佳适应</strong>（找容量最接近的空闲区）、<strong>最坏适应</strong>（总是选最大的空闲区）；另有<strong>快速适应、伙伴系统、哈希算法</strong>等索引式算法。
</div>
<div class="trap">
  <span class="label">易错点</span><br>
  <strong>内部碎片</strong>是分配给作业的区域内未被利用的部分（如固定分区、分页最后一页）；<strong>外部碎片</strong>是分区之间太小而无法利用的空闲间隙（如动态分区、分段）。"紧凑"只能消除外部碎片，不能消除内部碎片。
</div>
<div class="ok">
  <span class="label">要点</span><br>
  地址转换的三种方式：静态重定位（装入时一次完成）、动态重定位（运行时基址寄存器完成）、分页/分段（查表映射）。分页、分段、段页式是离散分配的核心，TLB 是加速地址转换的关键硬件。
</div>
</div>
"""


BODIES["ch3-2"] = r"""
<div class="panel">
<h2 class="sec">虚拟内存 · 一图解构</h2>

<div class="def">
  <div class="label">虚拟内存</div>
  基于<strong>局部性原理</strong>，作业只需把当前要用的部分页面/段装入内存即可运行；运行中按需把缺失部分调入，暂时不用的部分调出到外存，从而在逻辑上扩充内存容量。
</div>

<figure>
<svg viewBox="0 0 860 360" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="请求分页缺页中断处理流程">
  <defs>
    <marker id="ar" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="arr" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#C25450"/></marker>
    <marker id="arg" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#3E8E5A"/></marker>
  </defs>
  <rect width="860" height="360" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">请求分页：缺页中断处理流程</text>
  <!-- 开始 -->
  <rect x="30" y="44" width="230" height="44" rx="8" fill="#1F5C99"/>
  <text x="145" y="72" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">① 访问逻辑地址 → 查页表</text>
  <!-- 判断菱形 -->
  <polygon points="430,44 520,66 430,88 340,66" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/>
  <text x="430" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#A96A17">有效位=1？</text>
  <path d="M260 66 L335 66" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <!-- 命中分支 -->
  <rect x="560" y="44" width="270" height="44" rx="8" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="2"/>
  <text x="695" y="72" text-anchor="middle" font-size="12.5" font-weight="700" fill="#2E6E43">命中：合成物理地址，访问内存</text>
  <path d="M520 66 L555 66" stroke="#3E8E5A" stroke-width="2" marker-end="url(#arg)" fill="none"/>
  <text x="536" y="58" font-size="11" fill="#3E8E5A">是</text>
  <!-- 缺失处理链 -->
  <path d="M430 88 L430 116" stroke="#C25450" stroke-width="2" marker-end="url(#arr)" fill="none"/>
  <text x="440" y="106" font-size="11" fill="#C25450">否（缺页）</text>
  <rect x="80" y="120" width="290" height="42" rx="8" fill="#FBEFEF" stroke="#C25450" stroke-width="2"/>
  <text x="225" y="147" text-anchor="middle" font-size="12.5" font-weight="700" fill="#C25450">② 触发缺页中断，保护 CPU 现场</text>
  <path d="M225 162 L225 184" stroke="#C25450" stroke-width="2" marker-end="url(#arr)" fill="none"/>
  <rect x="80" y="188" width="290" height="42" rx="8" fill="#fff" stroke="#1F5C99" stroke-width="2"/>
  <text x="225" y="215" text-anchor="middle" font-size="12.5" fill="#4A5568">③ 查外存地址，寻找空闲页框</text>
  <path d="M225 230 L225 252" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <polygon points="225,254 320,278 225,302 130,278" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/>
  <text x="225" y="282" text-anchor="middle" font-size="12" font-weight="700" fill="#A96A17">有空闲页框？</text>
  <!-- 无空闲 -->
  <path d="M130 278 L70 278" stroke="#C25450" stroke-width="2" marker-end="url(#arr)" fill="none"/>
  <rect x="30" y="310" width="160" height="42" rx="8" fill="#FBEFEF" stroke="#C25450" stroke-width="2"/>
  <text x="110" y="330" text-anchor="middle" font-size="11.5" font-weight="700" fill="#C25450">④按算法选页换出</text>
  <text x="110" y="345" text-anchor="middle" font-size="10.5" fill="#C25450">脏页写回磁盘</text>
  <text x="92" y="271" font-size="11" fill="#C25450">否</text>
  <path d="M190 322 L400 292" stroke="#C25450" stroke-width="2" marker-end="url(#arr)" fill="none"/>
  <!-- 有空闲 / 调入 -->
  <path d="M320 278 L400 278" stroke="#3E8E5A" stroke-width="2" marker-end="url(#arg)" fill="none"/>
  <text x="344" y="271" font-size="11" fill="#3E8E5A">是</text>
  <rect x="405" y="256" width="200" height="44" rx="8" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="505" y="283" text-anchor="middle" font-size="12.5" font-weight="700" fill="#16467A">⑤ 调入所需页，更新页表</text>
  <path d="M505 256 L505 206" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <rect x="405" y="160" width="200" height="44" rx="8" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="2"/>
  <text x="505" y="187" text-anchor="middle" font-size="12.5" font-weight="700" fill="#2E6E43">⑥ 恢复现场，重执行指令</text>
  <text x="480" y="336" text-anchor="middle" font-size="11" fill="#7A8699">缺页中断属于内中断（异常），由内核完成调页</text>
</svg>
<figcaption>缺页处理：命中直接访问；缺失则保护现场、调页入内存（必要时先换出），再恢复现场重新执行</figcaption>
</figure>

<div class="grid">
  <div class="card"><h5>有效位 <span class="tag">存在位</span></h5><p>表示该页是否已调入内存，是触发缺页中断的判据。</p></div>
  <div class="card"><h5>访问位 <span class="tag">引用位</span></h5><p>记录页面最近是否被访问，供 CLOCK、LRU 等置换算法参考。</p></div>
  <div class="card"><h5>修改位 <span class="tag r">脏位</span></h5><p>记录页面是否被写过；换出时若被修改须写回外存，否则直接丢弃。</p></div>
  <div class="card"><h5>外存地址 <span class="tag g">调页依据</span></h5><p>指出该页在磁盘/交换区中的位置，缺页时据此调入。</p></div>
</div>
</div>

<div class="panel">
<h2 class="sec">页面置换算法</h2>

<figure>
<svg viewBox="0 0 860 280" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="CLOCK 时钟置换算法示意">
  <defs>
    <marker id="arr" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#C25450"/></marker>
  </defs>
  <rect width="860" height="280" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">CLOCK 时钟置换：循环扫描访问位，近似 LRU</text>
  <!-- 环 -->
  <circle cx="280" cy="152" r="100" fill="none" stroke="#E2E7EE" stroke-width="14" stroke-dasharray="6 5"/>
  <g font-size="12" font-weight="700" text-anchor="middle">
    <rect x="232" y="34" width="96" height="36" rx="6" fill="#E8F1F9" stroke="#1F5C99"/><text x="280" y="57" fill="#16467A">页0 a=1</text>
    <rect x="319" y="84" width="96" height="36" rx="6" fill="#E8F1F9" stroke="#1F5C99"/><text x="367" y="107" fill="#16467A">页1 a=1</text>
    <rect x="319" y="184" width="96" height="36" rx="6" fill="#FBEFEF" stroke="#C25450" stroke-width="2"/><text x="367" y="207" fill="#C25450">页2 a=0</text>
    <rect x="232" y="234" width="96" height="36" rx="6" fill="#E8F1F9" stroke="#1F5C99"/><text x="280" y="257" fill="#16467A">页3 a=1</text>
    <rect x="145" y="184" width="96" height="36" rx="6" fill="#E8F1F9" stroke="#1F5C99"/><text x="193" y="207" fill="#16467A">页4 a=1</text>
    <rect x="145" y="84" width="96" height="36" rx="6" fill="#E8F1F9" stroke="#1F5C99"/><text x="193" y="107" fill="#16467A">页5 a=1</text>
  </g>
  <!-- 指针 -->
  <path d="M280 152 L357 197" stroke="#C25450" stroke-width="2.5" marker-end="url(#arr)" fill="none"/>
  <text x="280" y="146" text-anchor="middle" font-size="11" fill="#C25450">扫描指针</text>
  <!-- 说明 -->
  <rect x="510" y="52" width="320" height="190" rx="10" fill="#FFF6E9" stroke="#E8A33D"/>
  <text x="526" y="78" font-size="13" font-weight="700" fill="#A96A17">扫描规则</text>
  <text x="526" y="106" font-size="12" fill="#4A5568">• 访问位 a = 1 → 清 0，指针前移</text>
  <text x="526" y="132" font-size="12" fill="#4A5568">• 访问位 a = 0 → 淘汰该页</text>
  <text x="526" y="158" font-size="12" fill="#4A5568">• 指针按时钟方向循环移动</text>
  <text x="526" y="190" font-size="12" font-weight="700" fill="#C25450">图中指向页2(a=0) → 淘汰页2</text>
  <text x="526" y="218" font-size="11.5" fill="#7A8699">改进型结合修改位，优先淘汰(0,0)页</text>
</svg>
<figcaption>CLOCK 用一个循环队列和访问位近似 LRU：遇到 a=0 即淘汰，a=1 则清零后继续扫描</figcaption>
</figure>

<div class="grid">
  <div class="card"><h5>OPT <span class="tag">最优基准</span></h5><p>淘汰以后最长时间不再访问的页，缺页率最低；但需预知未来引用序列，不可实现，只作评价基准。</p></div>
  <div class="card"><h5>FIFO <span class="tag r">最简单</span></h5><p>淘汰最先进入内存的页，实现简单；但可能出现 Belady 异常，性能较差。</p></div>
  <div class="card"><h5>LRU <span class="tag g">性能近优</span></h5><p>淘汰最近最久未使用的页，依据"最近过去"推断"近期未来"，性能好但需硬件或栈支持，开销大。</p></div>
  <div class="card"><h5>CLOCK <span class="tag">折中实用</span></h5><p>用访问位做循环扫描，是 LRU 的低成本近似，兼顾性能与实现代价，被广泛采用。</p></div>
</div>
<div class="warn">
  <span class="label">Belady 异常</span><br>
  采用 FIFO 时，给进程分配的页框数增加，缺页率反而可能上升，称为 Belady 异常。OPT 与 LRU 属于"栈式算法"，不会出现该现象。
</div>
</div>

<div class="panel">
<h2 class="sec">抖动、工作集与映射文件</h2>

<figure>
<svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="抖动与工作集：缺页率随页框数变化曲线">
  <rect width="860" height="300" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">抖动与工作集：页框数不足时缺页率骤升</text>
  <!-- 坐标轴 -->
  <line x1="90" y1="250" x2="810" y2="250" stroke="#4A5568" stroke-width="2"/>
  <line x1="90" y1="250" x2="90" y2="50" stroke="#4A5568" stroke-width="2"/>
  <path d="M810 250 L802 246 L802 254 Z" fill="#4A5568"/>
  <path d="M90 50 L86 58 L94 58 Z" fill="#4A5568"/>
  <text x="812" y="270" font-size="12" fill="#4A5568">分配页框数 →</text>
  <text x="34" y="52" font-size="12" fill="#4A5568">缺页率</text>
  <!-- 抖动区阴影 -->
  <rect x="92" y="56" width="180" height="192" fill="#FBEFEF" opacity="0.7"/>
  <text x="182" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#C25450">抖动区</text>
  <text x="182" y="94" text-anchor="middle" font-size="11" fill="#C25450">页框数 &lt; 工作集</text>
  <!-- 曲线 -->
  <path d="M92 80 C 150 170, 220 224, 300 238 C 400 248, 560 248, 800 248" fill="none" stroke="#1F5C99" stroke-width="3"/>
  <!-- 工作集分界虚线 -->
  <line x1="272" y1="60" x2="272" y2="250" stroke="#E8A33D" stroke-width="2" stroke-dasharray="6 4"/>
  <text x="272" y="54" text-anchor="middle" font-size="11.5" font-weight="700" fill="#A96A17">工作集 W</text>
  <text x="430" y="232" font-size="12" fill="#3E8E5A">合理区：驻留集 ≈ 工作集</text>
  <text x="640" y="232" font-size="12" fill="#7A8699">页框过多 → 浪费内存</text>
  <text x="450" y="286" text-anchor="middle" font-size="12" fill="#4A5568">工作集是某段时间 Δ 内进程实际访问的页面集合，驻留集应与它匹配</text>
</svg>
<figcaption>缺页率随页框数增加而下降；页框少于工作集时陷入抖动，过多则浪费内存</figcaption>
</figure>

<div class="table-wrap">
<table>
<thead><tr><th>策略</th><th>页框分配</th><th>置换范围</th></tr></thead>
<tbody>
<tr><td><strong>固定分配局部置换</strong></td><td>每进程页框数固定不变</td><td>只在本进程页面内置换</td></tr>
<tr><td><strong>可变分配全局置换</strong></td><td>可从全局为进程增减页框</td><td>换出范围是整个系统</td></tr>
<tr><td><strong>可变分配局部置换</strong></td><td>页框数可动态调整</td><td>调整后仍只在本进程内置换</td></tr>
</tbody>
</table>
</div>

<div class="warn">
  <span class="label">抖动（颠簸）</span><br>
  分配页框不足或多道程序度过高时，进程频繁缺页，大部分时间花在页面换入换出而非有效计算上，称为抖动。工作集是某段时间间隔 Δ 里进程实际要访问页面的集合，记为 w(t,Δ)，Δ 称为窗口尺寸，且 w(t,Δ) 是 Δ 的非降函数；驻留集应与它匹配，过小则抖动，过大则浪费。
</div>
<div class="ok">
  <span class="label">要点</span><br>
  <strong>内存映射文件</strong>把磁盘文件映射到进程地址空间，按页访问、读写经内存完成，减少数据拷贝并支持多进程共享。有效访问时间 EAT =（1−缺页率 p）×访存时间 + p ×（缺页处理时间 + 访存时间）。
</div>
</div>
"""
