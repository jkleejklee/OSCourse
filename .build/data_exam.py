# -*- coding: utf-8 -*-
"""历年真题页正文（HTML 片段）。题干、答案、解析均来自公开真题资料，未编造。"""

BODIES = {}

BODIES["ch2-3"] = r"""
<div class="panel">
<h2 class="sec">真题 · 同步与互斥</h2>
<div class="exam">
  <div class="exam-head">
    <span class="exam-year">2009 统考 · 第 45 题</span>
    <span class="chip sc">7 分</span>
    <span class="chip">综合应用题</span>
    <span class="chip pt">考查点：信号量机制 / 生产者—消费者 / 同步与互斥</span>
  </div>
  <div class="exam-stem">三个进程 P1、P2、P3 互斥使用一个包含 N（N&gt;0）个单元的缓冲区。P1 每次用 <code>produce()</code> 生成一个正整数并用 <code>put()</code> 送入缓冲区某一空单元中；P2 每次用 <code>getodd()</code> 从该缓冲区中取出一个奇数并用 <code>countodd()</code> 统计奇数个数；P3 每次用 <code>geteven()</code> 从该缓冲区中取出一个偶数并用 <code>counteven()</code> 统计偶数个数。请用信号量机制实现这三个进程的同步与互斥活动，并说明所定义信号量的含义。（要求用伪代码描述）</div>
  <div class="ans">
    <b>参考答案</b><br>
    <pre><code>semaphore mutex = 1;   <span class="cm">// 互斥信号量，保证互斥访问缓冲区</span>
semaphore empty = N;   <span class="cm">// 同步信号量，缓冲区空单元数</span>
semaphore odd = 0;     <span class="cm">// 同步信号量，缓冲区中奇数个数</span>
semaphore even = 0;    <span class="cm">// 同步信号量，缓冲区中偶数个数</span>

process P1() {                       <span class="cm">// 生产者</span>
    while (1) {
        int num = produce();         <span class="cm">// 生成一个正整数</span>
        P(empty);                    <span class="cm">// 申请一个空缓冲区</span>
        P(mutex);                    <span class="cm">// 进入临界区</span>
        put(num);                    <span class="cm">// 放入缓冲区</span>
        V(mutex);                    <span class="cm">// 退出临界区</span>
        if (num % 2 == 1) V(odd);    <span class="cm">// 奇数，通知 P2</span>
        else            V(even);    <span class="cm">// 偶数，通知 P3</span>
    }
}
process P2() {                       <span class="cm">// 奇数消费者</span>
    while (1) {
        P(odd);                      <span class="cm">// 等待奇数</span>
        P(mutex);
        getodd();
        V(mutex);
        V(empty);                    <span class="cm">// 释放一个空单元</span>
        countodd();
    }
}
process P3() {                       <span class="cm">// 偶数消费者</span>
    while (1) {
        P(even);                     <span class="cm">// 等待偶数</span>
        P(mutex);
        geteven();
        V(mutex);
        V(empty);
        counteven();
    }
}</code></pre>
  </div>
  <div class="explain">
    <span class="label">解析</span>
    缓冲区是临界资源，三个进程对其的访问必须用 <code>mutex</code>（初值 1）互斥。同步关系有三组：① 缓冲区满时 P1 须等待，用 <code>empty</code>（初值 N）控制空位数；② P2 只能取奇数，用 <code>odd</code>（初值 0）与 P1 同步；③ P3 只能取偶数，用 <code>even</code>（初值 0）与 P1 同步。P1 放入数据后按奇偶性 V(odd) 或 V(even) 唤醒对应消费者；P2/P3 取走数据后 V(empty) 归还空位。<br>
    <strong>关键点：P 操作顺序不能颠倒</strong> —— 必须先 P(empty)（同步）再 P(mutex)（互斥），否则缓冲区满时 P1 占着 mutex 阻塞，P2/P3 也无法进入临界区取数，形成死锁。
  </div>
</div>
</div>

<div class="panel">
<h2 class="sec">同考点真题速览</h2>
<div class="table-wrap">
<table>
<thead><tr><th>年份·题号</th><th>考查点</th><th>题型</th></tr></thead>
<tbody>
<tr><td>2011 · 45</td><td>同步与互斥（服务与被服务）</td><td>综合题</td></tr>
<tr><td>2013 · 45</td><td>生产者—消费者</td><td>综合题</td></tr>
<tr><td>2014 · 47</td><td>多生产者—多消费者</td><td>综合题</td></tr>
<tr><td>2015 · 45</td><td>生产者—消费者</td><td>综合题</td></tr>
<tr><td>2019 · 43</td><td>哲学家进餐问题</td><td>综合题</td></tr>
</tbody>
</table>
</div>
</div>
"""
