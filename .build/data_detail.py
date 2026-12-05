# -*- coding: utf-8 -*-
"""知识点详解页正文（HTML 片段）。图均为本地内联 SVG 绘制。"""

BODIES = {}

BODIES["ch2-3"] = r"""
<div class="panel">
<h2 class="sec">同步与互斥 · 一图解构</h2>

<figure>
<svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="并发进程与临界区示意">
  <defs>
    <marker id="ar" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="arr" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#C25450"/></marker>
  </defs>
  <rect x="0" y="0" width="860" height="300" fill="#fff"/>
  <text x="430" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">多个并发进程争用同一临界资源</text>
  <!-- 三个进程 -->
  <g font-size="13" fill="#fff" font-weight="700" text-anchor="middle">
    <rect x="40" y="70" width="140" height="52" rx="9" fill="#1F5C99"/><text x="110" y="102">进程 P1</text>
    <rect x="40" y="150" width="140" height="52" rx="9" fill="#1F5C99"/><text x="110" y="182">进程 P2</text>
    <rect x="40" y="230" width="140" height="52" rx="9" fill="#1F5C99"/><text x="110" y="262">进程 P3</text>
  </g>
  <!-- 汇入箭头 -->
  <path d="M180 96 L300 138" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <path d="M180 176 L300 176" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <path d="M180 256 L300 214" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <!-- 临界区 -->
  <rect x="305" y="110" width="230" height="132" rx="12" fill="#FBEFEF" stroke="#C25450" stroke-width="2"/>
  <text x="420" y="140" text-anchor="middle" font-size="14" font-weight="700" fill="#C25450">临界区 Critical Section</text>
  <text x="420" y="168" text-anchor="middle" font-size="12.5" fill="#7A8699">访问临界资源的那段代码</text>
  <text x="420" y="192" text-anchor="middle" font-size="12.5" fill="#7A8699">同一时刻只允许一个进程进入</text>
  <rect x="345" y="206" width="150" height="22" rx="6" fill="#C25450"/>
  <text x="420" y="221" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">mutex（互斥锁）</text>
  <!-- 右侧互斥说明 -->
  <path d="M535 176 L600 176" stroke="#C25450" stroke-width="2" marker-end="url(#arr)" fill="none"/>
  <rect x="605" y="118" width="220" height="116" rx="10" fill="#FFF6E9" stroke="#E8A33D"/>
  <text x="715" y="146" text-anchor="middle" font-size="13" font-weight="700" fill="#A96A17">互斥互斥（Indirect）</text>
  <text x="715" y="170" text-anchor="middle" font-size="12" fill="#7A8699">竞争同一资源，互相排斥</text>
  <text x="715" y="192" text-anchor="middle" font-size="12" fill="#7A8699">如：打印机、共享变量</text>
  <text x="715" y="214" text-anchor="middle" font-size="12" fill="#7A8699">"忙则等待"</text>
</svg>
<figcaption>并发进程与临界区：互斥保证任一时刻只有一个进程进入临界区</figcaption>
</figure>

<div class="grid">
  <div class="card">
    <h5>互斥 <span class="tag r">间接制约</span></h5>
    <p>多个进程争用<strong>同一临界资源</strong>而互相排斥。如多个进程同时写同一个共享文件。</p>
  </div>
  <div class="card">
    <h5>同步 <span class="tag g">直接制约</span></h5>
    <p>多个进程为完成同一任务，必须按<strong>约定的先后次序</strong>协作。如 P1 生产后 P2 才能消费。</p>
  </div>
</div>

<div class="def">
  <div class="label">同步机制四原则</div>
  <strong>空闲让进</strong>· 临界区空则允许进入　｜　<strong>忙则等待</strong>· 已有进程进入则其余等待　｜　
  <strong>有限等待</strong>· 等待时间有限，不能无限期　｜　<strong>让权等待</strong>· 等待时释放 CPU，避免忙等
</div>
</div>

<div class="panel">
<h2 class="sec">实现手段演进</h2>
<ol class="steps">
  <li><strong>软件方法</strong> —— 单标志、双标志先检/后检、Peterson 算法。纯软件实现互斥，但大多存在忙等或难以保证正确性。</li>
  <li><strong>硬件方法</strong> —— 关中断、Test-and-Set（TS）、Swap 等原子指令。借助硬件原子性简化实现，但仍多为忙等。</li>
  <li><strong>信号量 Semaphore</strong> —— P(wait)/V(signal) 原语，记录型信号量带等待队列，可实现"让权等待"。</li>
  <li><strong>锁 Lock</strong> —— 互斥锁（mutex）、读写锁、自旋锁。读写锁允许多个读者并发，写者独占。</li>
  <li><strong>条件变量 Condition Variable</strong> —— wait 使线程阻塞并释放锁，signal 唤醒等待者，须与互斥锁配合。</li>
</ol>

<figure>
<svg viewBox="0 0 860 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="记录型信号量 P V 操作流程">
  <rect width="860" height="250" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">记录型信号量的 P / V 原语</text>
  <!-- P 操作 -->
  <rect x="60" y="52" width="330" height="170" rx="12" fill="#E8F1F9" stroke="#1F5C99"/>
  <text x="225" y="78" text-anchor="middle" font-size="14" font-weight="700" fill="#16467A">P(S) · wait · 申请资源</text>
  <g font-size="12.5" fill="#4A5568">
    <text x="82" y="106">① S.value − −</text>
    <text x="82" y="134">② 若 S.value ≥ 0 → 继续执行</text>
    <text x="82" y="162">③ 若 S.value &lt; 0 → 阻塞</text>
    <text x="100" y="186" fill="#C25450">进入 S.queue 等待队列，让出 CPU</text>
  </g>
  <!-- V 操作 -->
  <rect x="470" y="52" width="330" height="170" rx="12" fill="#ECF5EE" stroke="#3E8E5A"/>
  <text x="635" y="78" text-anchor="middle" font-size="14" font-weight="700" fill="#2E6E43">V(S) · signal · 释放资源</text>
  <g font-size="12.5" fill="#4A5568">
    <text x="492" y="106">① S.value + +</text>
    <text x="492" y="134">② 若 S.value &gt; 0 → 直接返回</text>
    <text x="492" y="162">③ 若 S.value ≤ 0 → 唤醒</text>
    <text x="510" y="186" fill="#3E8E5A">从 S.queue 唤醒一个等待进程</text>
  </g>
</svg>
<figcaption>P 操作可能使其阻塞（让权等待），V 操作负责唤醒等待者</figcaption>
</figure>

<div class="note">
  <span class="label">信号量初值口径</span><br>
  互斥信号量初值 = 1；同步信号量初值 = 0 或可用资源数。记录型信号量内部含等待队列，是克服"忙等"的关键。
</div>
</div>

<div class="panel">
<h2 class="sec">三大经典同步问题</h2>
<div class="table-wrap">
<table>
<thead><tr><th>问题</th><th>核心约束</th><th>典型信号量 / 做法</th></tr></thead>
<tbody>
<tr><td><strong>生产者—消费者</strong></td><td>缓冲区未满才能放、未空才能取；对缓冲区的存取须互斥</td><td><code>empty=n</code>、<code>full=0</code>、<code>mutex=1</code></td></tr>
<tr><td><strong>读者—写者</strong></td><td>多读者可同时读；写者独占；可读优先/写优先/公平</td><td><code>readcount</code> + 保护计数的互斥量 + 写互斥量</td></tr>
<tr><td><strong>哲学家进餐</strong></td><td>每人需同时拿到左右两根筷子，否则循环等待死锁</td><td>限制人数 / 奇偶不同取筷顺序 / 信号量统一分配</td></tr>
</tbody>
</table>
</div>

<figure>
<svg viewBox="0 0 860 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="生产者消费者模型">
  <rect width="860" height="240" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">生产者—消费者：有界缓冲区模型</text>
  <!-- 生产者 -->
  <rect x="40" y="90" width="150" height="60" rx="10" fill="#1F5C99"/>
  <text x="115" y="116" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">生产者</text>
  <text x="115" y="136" text-anchor="middle" font-size="11.5" fill="#CFE2F3">P(empty) P(mutex)</text>
  <!-- buffer -->
  <rect x="300" y="80" width="260" height="80" rx="10" fill="#fff" stroke="#1F5C99" stroke-width="2"/>
  <g fill="#E8F1F9" stroke="#1F5C99">
    <rect x="312" y="92" width="44" height="56" rx="4"/><rect x="362" y="92" width="44" height="56" rx="4"/>
    <rect x="412" y="92" width="44" height="56" rx="4"/><rect x="462" y="92" width="44" height="56" rx="4"/>
    <rect x="512" y="92" width="36" height="56" rx="4" fill="#fff" stroke-dasharray="4 3"/>
  </g>
  <text x="430" y="176" text-anchor="middle" font-size="12" fill="#7A8699">有界缓冲区 Buffer（容量 n）</text>
  <!-- 消费者 -->
  <rect x="670" y="90" width="150" height="60" rx="10" fill="#3E8E5A"/>
  <text x="745" y="116" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">消费者</text>
  <text x="745" y="136" text-anchor="middle" font-size="11.5" fill="#D7EFDE">P(full) P(mutex)</text>
  <!-- arrows -->
  <path d="M190 120 L295 120" stroke="#1F5C99" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <path d="M565 120 L665 120" stroke="#3E8E5A" stroke-width="2" marker-end="url(#ar)" fill="none"/>
  <text x="115" y="176" text-anchor="middle" font-size="11.5" fill="#C25450">V(full) V(mutex)</text>
  <text x="745" y="176" text-anchor="middle" font-size="11.5" fill="#C25450">V(empty) V(mutex)</text>
</svg>
<figcaption>生产者消费者：empty 与 full 保证同步，mutex 保证对缓冲区的互斥访问</figcaption>
</figure>

<div class="trap">
  <span class="label">易错点</span><br>
  P 操作的顺序不能颠倒：生产者必须<strong>先 P(empty) 再 P(mutex)</strong>，否则当缓冲区满时占有 mutex 阻塞，消费者也无法取走产品，形成死锁。
</div>
</div>
"""
