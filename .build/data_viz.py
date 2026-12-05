# -*- coding: utf-8 -*-
"""可视化演示页正文（HTML 片段）。仅 ch2-2 进程调度有内容。
交互逻辑在 assets/viz.js，样式在 assets/viz.css。"""

BODIES = {}

BODIES["ch2-2"] = r"""
<div class="panel viz-panel">
  <h2 class="sec">进程调度 · 交互式动画演示</h2>
  <p class="viz-intro">一个 CPU 同一时刻只能运行一个进程，就绪队列里却可能有多个。调度策略决定派发时谁离开队列。这里对同一组进程分别使用 <strong>FCFS、SJF、Round Robin</strong>，逐步观察队列、CPU 与甘特图的变化，并直接比较等待时间与周转时间。</p>

  <!-- 算法选择 -->
  <div class="viz-toolbar">
    <div class="algo-tabs" role="tablist">
      <button type="button" class="algo-tab on" data-algo="fcfs">FCFS 先来先服务</button>
      <button type="button" class="algo-tab" data-algo="sjf">SJF 短作业优先</button>
      <button type="button" class="algo-tab" data-algo="rr">Round Robin 时间片轮转</button>
    </div>
    <div class="quantum-ctrl" id="quantumCtrl" hidden>
      <label for="quantum">时间片 = <b id="quantumVal">2</b></label>
      <input type="range" id="quantum" min="1" max="4" value="2">
    </div>
  </div>

  <!-- 固定输入 -->
  <div class="viz-inputs">
    <div class="viz-inputs-head"><span class="ic">⚙</span> 进程输入（固定示例）</div>
    <div class="proc-inputs" id="procInputs">
      <div class="pi-row"><span class="pi-name">P1</span><span>到达 <b>0</b></span><span>burst <b>5</b></span></div>
      <div class="pi-row"><span class="pi-name">P2</span><span>到达 <b>1</b></span><span>burst <b>3</b></span></div>
      <div class="pi-row"><span class="pi-name">P3</span><span>到达 <b>2</b></span><span>burst <b>1</b></span></div>
      <div class="pi-row"><span class="pi-name">P4</span><span>到达 <b>3</b></span><span>burst <b>2</b></span></div>
    </div>
    <div class="viz-note">长任务先到，三个短任务随后到达 —— 便于观察不同策略下的"护航效应"与公平性差异。单 CPU、CPU 密集型、已知 burst、零切换开销。</div>
  </div>

  <!-- 主舞台 -->
  <div class="viz-stage">
    <div class="stage-head">
      <span class="policy-name" id="policyName">Policy: First-Come First-Served</span>
      <span class="clock">t = <b id="clock">0</b></span>
    </div>

    <div class="stage-grid">
      <!-- 进程卡片 -->
      <div class="stage-col procs-col">
        <div class="col-title">进程 Processes</div>
        <div id="procCards" class="proc-cards"></div>
      </div>
      <!-- 就绪队列 -->
      <div class="stage-col queue-col">
        <div class="col-title">就绪队列 Ready Queue</div>
        <div id="readyQueue" class="ready-queue"><span class="empty-hint">空</span></div>
      </div>
      <!-- CPU -->
      <div class="stage-col cpu-col">
        <div class="col-title">CPU</div>
        <div class="cpu-box" id="cpuBox"><span class="cpu-idle">Idle</span></div>
        <div class="slice-wrap" id="sliceWrap" hidden><div class="slice-fill" id="sliceFill"></div></div>
      </div>
    </div>

    <!-- 甘特图 -->
    <div class="gantt-area">
      <div class="col-title">甘特图 Gantt Chart</div>
      <div class="gantt-scroll"><div id="gantt" class="gantt"></div></div>
      <div class="gantt-axis" id="ganttAxis"></div>
    </div>
  </div>

  <!-- 播放控制 -->
  <div class="viz-controls">
    <span class="step-info">步骤 <b id="stepCur">1</b> / <b id="stepTotal">1</b></span>
    <button type="button" class="ctrl-btn" id="btnReset" title="重置">⟲</button>
    <button type="button" class="ctrl-btn" id="btnPrev" title="上一步">◀</button>
    <button type="button" class="ctrl-btn play" id="btnPlay" title="播放/暂停">▶</button>
    <button type="button" class="ctrl-btn" id="btnNext" title="下一步">▶|</button>
    <div class="speed-ctrl">
      <button type="button" class="speed-btn" data-speed="0.5">0.5×</button>
      <button type="button" class="speed-btn on" data-speed="1">1×</button>
      <button type="button" class="speed-btn" data-speed="2">2×</button>
    </div>
    <span class="time-info"><b id="timeCur">0</b> / <b id="timeTotal">0</b></span>
  </div>

  <!-- 结果统计 -->
  <div class="viz-stats">
    <div class="stats-title">本步状态说明</div>
    <div class="step-desc" id="stepDesc">点击播放或下一步开始演示。</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>进程</th><th>到达</th><th>burst</th><th>完成</th><th>周转时间</th><th>等待时间</th></tr></thead>
        <tbody id="statBody"></tbody>
        <tfoot id="statFoot"></tfoot>
      </table>
    </div>
  </div>

  <!-- 策略比较 -->
  <div class="compare-area">
    <div class="stats-title">三种策略对比（本输入）</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>调度策略</th><th>平均等待</th><th>平均周转</th><th>甘特图</th></tr></thead>
        <tbody>
          <tr><td><strong>FCFS</strong></td><td>4.00</td><td>6.75</td><td><code>P1[0,5] P2[5,8] P3[8,9] P4[9,11]</code></td></tr>
          <tr><td><strong>SJF</strong>（非抢占）</td><td>3.25</td><td>6.00</td><td><code>P1[0,5] P3[5,6] P4[6,8] P2[8,11]</code></td></tr>
          <tr><td><strong>Round Robin</strong>（片长 2）</td><td>4.50</td><td>7.25</td><td><code>P1[0,2] P2[2,4] P3[4,5] P1[5,7] P4[7,9] P2[9,10] P1[10,11]</code></td></tr>
        </tbody>
      </table>
    </div>
    <div class="compare-note">
      <div class="cn ok"><b>SJF</b> 在本例平均值最好：作业几乎同时可用且长度已知时，非抢占的短到长顺序可最小化平均等待。但需预知 burst，长任务可能饥饿。</div>
      <div class="cn"><b>Round Robin</b> 平均值最差，却让就绪任务轮流获得服务（本例 t=7 时四个进程都已首次上 CPU），交互系统重视首次响应与公平性。</div>
      <div class="cn"><b>FCFS</b> 按到达顺序公平，但长 burst 会挡住后面的短任务，产生"护航效应"（P3 只做 1 单位工作却等待 6 单位）。</div>
    </div>
  </div>

  <!-- 算法伪代码 -->
  <div class="code-area">
    <div class="stats-title">调度算法伪代码（当前策略：<span id="codeAlgoName">FCFS</span>）</div>
    <pre><code id="algoCode"></code></pre>
  </div>
</div>
"""
