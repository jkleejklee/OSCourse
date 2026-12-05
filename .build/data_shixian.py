# -*- coding: utf-8 -*-
"""真实操作系统实现页正文（HTML 片段）——手写样板（ch2-3）。
其余知识点见 parts/shixian_*.py。遵循 WRITESPEC_IMPL.md 规范。"""

BODIES = {}

BODIES["ch2-3"] = r"""
<div class="panel">
<h2 class="sec">同步与互斥 · 真实系统实现</h2>
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>

<h3 class="sub">Linux · futex 与内核互斥</h3>
<p>Linux 的线程同步基石是 <strong>futex</strong>（快速用户态互斥量）：它用一个整数作为锁，无竞争时加锁/解锁完全在用户态用原子指令完成，只有发生争用时才通过系统调用陷入内核，把等待者挂入等待队列睡眠，从而兼顾性能与"让权等待"。内核中还用自旋锁（不可睡眠、短临界区）与互斥锁（可睡眠、长临界区）分别应对不同场景。</p>
<pre><code><span class="cm"># 观察线程的锁竞争与 futex 系统调用</span>
strace -e trace=futex -p &lt;PID&gt;
cat /proc/&lt;PID&gt;/task/&lt;TID&gt;/wchan
perf lock report</code></pre>
<div class="note"><span class="label">要点</span><br>原子指令（如 x86 的 lock cmpxchg）保证读-改-写的原子性，是 Test-and-Set / Swap 在实际 CPU 上的落地；futex 在此基础上把"忙等"优化为"睡眠等待"。</div>

<h3 class="sub">Windows · 同步对象的观测</h3>
<p>Windows 提供临界区（进程内、用户态快速路径）、互斥体（内核对象、可跨进程）、事件与信号量等同步对象，等待时线程让出 CPU。系统层面可用命令观察锁竞争与句柄情况。</p>
<pre><code><span class="cm">:: 查看进程与线程</span>
tasklist
tasklist /FI "PID eq 1234"
wmic process where ProcessId=1234 get ThreadCount,HandleCount
<span class="cm">:: PowerShell 查看等待链与句柄</span>
Get-Process -Id 1234 | Select-Object Threads,HandleCount</code></pre>

<h3 class="sub">HarmonyOS · 轻量锁与原子操作</h3>
<p>面向 IoT 与实时场景，鸿蒙轻量内核 LiteOS-M 提供互斥锁与信号量，互斥锁支持优先级继承以缓解优先级反转；标准系统基于 OpenHarmony 内核，同样以 futex 支撑用户态锁。原子操作由架构无关的原子封装提供 CAS 原语。当高优先级任务等待低优先级任务持有的锁时，系统临时提升持锁者优先级，防止中等优先级任务插队造成"优先级反转"，这是实时系统互斥实现的关键增强。</p>

<h3 class="sub">Android · Monitor 与 Binder 锁序</h3>
<p>Android 在 Native 层沿用 Linux 的 pthread 互斥量与 futex；Java/Kotlin 层的 <code>synchronized</code> 由 ART 虚拟机的 Monitor（互斥量加条件变量）实现，基于 AQS 的 <code>ReentrantLock</code> 最终也落到 futex 等待。由于 Binder 跨进程调用中若服务端持锁回调客户端容易与客户端锁顺序形成环路，系统服务强调固定的锁层级，并避免在持锁时跨进程回调。</p>

<h3 class="sub">macOS · XNU 的同步原语</h3>
<p>macOS 的 XNU 内核提供 <code>os_unfair_lock</code>、<code>pthread_mutex</code> 等同步原语。早期的 <code>OSSpinLock</code> 因在优先级反转场景下会浪费大量 CPU 而被废弃，取而代之的 <code>os_unfair_lock</code> 在等待时进入内核阻塞而不再空转；内核态还提供互斥锁与读写锁，并按是否需要睡眠选择自旋或阻塞式等待。</p>
</div>
"""
