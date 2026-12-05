# -*- coding: utf-8 -*-
"""第5章可视化演示正文片段：I/O控制方式、SPOOLing、磁盘调度。"""

BODIES = {}

BODIES["ch5-1"] = r"""
<style>
.io-stage{border:1px solid var(--line);border-radius:10px;overflow:hidden;margin-bottom:16px}
.io-head{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;padding:10px 16px;background:var(--bg);border-bottom:1px solid var(--line)}
.io-hint{font-size:12px;color:var(--ink-faint)}
.io-body{padding:14px 16px;background:var(--paper)}
.io-block-title{font-size:12px;font-weight:700;color:var(--ink-faint);letter-spacing:.05em;margin:2px 0 10px}
.io-comps{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:14px}
.io-comp{border:1px solid var(--line);border-radius:8px;padding:10px 6px;background:var(--bg);text-align:center;transition:.2s}
.io-comp .ct{font-size:13px;font-weight:700;color:var(--ink-soft)}
.io-comp .cs{font-size:11px;color:var(--ink-faint);margin-top:3px}
.io-comp.active{border-color:var(--accent);background:var(--accent-soft);box-shadow:0 2px 8px rgba(31,92,153,.16)}
.io-comp.active .ct{color:var(--accent-deep)}
.io-comp.active .cs{color:var(--accent)}
.io-flow{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;margin-bottom:6px}
.fnode{border:1px solid var(--line);border-radius:8px;padding:8px 11px;background:var(--bg);font-size:12.5px;color:var(--ink-faint);min-width:60px;text-align:center;transition:.25s}
.fnode.hot{border-color:#3E8E5A;background:#ECF5EE;color:#2E6B44;font-weight:700}
.farrow{width:24px;text-align:center;color:var(--line);font-size:15px;transition:.25s}
.farrow.hot{color:#3E8E5A;font-weight:700}
.io-flow-note{font-size:12px;color:var(--ink-soft);text-align:center;margin-bottom:14px;min-height:18px}
.io-tl{margin-top:4px}
.tl-row{display:flex;align-items:center;gap:8px;margin-bottom:6px}
.tl-label{width:92px;flex:0 0 92px;font-size:11.5px;color:var(--ink-faint);text-align:right}
.tl-cells{display:flex;gap:3px;flex:1}
.tl-cell{height:26px;flex:1;border-radius:4px;background:var(--bg);border:1px solid var(--line);font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center;color:var(--ink-faint);transition:.25s}
.tl-cell.cur{outline:2px solid var(--accent);outline-offset:1px}
.tl-cell.s-init{background:#F6BD16;border-color:#F6BD16;color:#6B4E00}
.tl-cell.s-poll{background:#FCE8E6;border-color:#C25450;color:#C25450}
.tl-cell.s-xfer{background:#5B8FF9;border-color:#5B8FF9;color:#fff}
.tl-cell.s-irq{background:#9270CA;border-color:#9270CA;color:#fff}
.tl-cell.s-idle{background:#ECF5EE;border-color:#9CCFB0;color:#3E8E5A}
.tl-cell.s-done{background:#E2E7EE;border-color:#CBD5E0;color:var(--ink-soft)}
.tl-cell.s-work{background:#5AD8A6;border-color:#5AD8A6;color:#fff}
.tl-cell.s-none{background:var(--bg)}
.tl-cell.s-future{background:repeating-linear-gradient(45deg,#F6F7F9,#F6F7F9 4px,#EEF1F5 4px,#EEF1F5 8px)}
.io-legend{display:flex;flex-wrap:wrap;gap:10px 16px;margin-top:12px;font-size:11.5px;color:var(--ink-soft)}
.io-legend .lg{display:flex;align-items:center;gap:5px}
.io-legend .sw{width:14px;height:14px;border-radius:3px;display:inline-block}
.io-metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:14px}
.met{background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:10px 8px;text-align:center}
.met .mv{font-size:19px;font-weight:800;color:var(--accent-deep);font-family:var(--mono)}
.met .ml{font-size:11.5px;color:var(--ink-faint);margin-top:3px}
.viz-table tr.cur td{background:var(--accent-soft);color:var(--accent-deep)}
@media(max-width:760px){.io-comps{grid-template-columns:repeat(2,1fr)}.io-metrics{grid-template-columns:repeat(2,1fr)}.tl-label{width:64px;flex-basis:64px}}
</style>
<div class="panel viz-panel">
  <h2 class="sec">I/O 控制方式 · 交互式动画演示</h2>
  <p class="viz-intro">一次 I/O 数据传输到底要 CPU 操多少心？这里对同一块数据（4 个字）分别采用 <strong>程序查询、中断驱动、DMA、通道</strong> 四种控制方式，逐步观察 CPU、设备控制器、DMA 与通道谁在工作、数据沿哪条通路流动，并用时间轴对比 CPU 忙碌 / 空闲 / 被中断的时隙，直观看出 CPU 介入程度与效率的差别。</p>

  <div class="viz-toolbar">
    <div class="algo-tabs" role="tablist">
      <button type="button" class="algo-tab on" data-algo="poll">程序查询（轮询）</button>
      <button type="button" class="algo-tab" data-algo="irq">中断驱动</button>
      <button type="button" class="algo-tab" data-algo="dma">DMA 控制</button>
      <button type="button" class="algo-tab" data-algo="ch">通道控制</button>
    </div>
  </div>

  <div class="io-stage">
    <div class="io-head">
      <span class="policy-name" id="ioPolicy">程序查询（轮询） · Programmed I/O</span>
      <span class="clock">时隙 <b id="ioTick">1</b></span>
      <span class="io-hint" id="ioHint">数据块 = 4 个字　|　数据通路：经过 CPU</span>
    </div>
    <div class="io-body">
      <div class="io-block-title">① 当前工作部件（高亮者为正在工作的部件）</div>
      <div class="io-comps">
        <div class="io-comp" id="compCpu"><div class="ct">CPU</div><div class="cs">中央处理器</div></div>
        <div class="io-comp" id="compDev"><div class="ct">设备控制器</div><div class="cs">设备接口</div></div>
        <div class="io-comp" id="compDma"><div class="ct">DMA 控制器</div><div class="cs">块传送</div></div>
        <div class="io-comp" id="compCh"><div class="ct">通道</div><div class="cs">专用 I/O 处理器</div></div>
      </div>

      <div class="io-block-title">② 数据通路（绿色高亮表示此刻有数据在流动）</div>
      <div class="io-flow" id="ioFlow"></div>
      <div class="io-flow-note" id="ioFlowNote">点击播放或下一步开始演示。</div>

      <div class="io-block-title">③ CPU 与设备活动时间轴（逐时隙累积）</div>
      <div class="io-tl">
        <div class="tl-row"><div class="tl-label">CPU 状态</div><div class="tl-cells" id="ioCpuRow"></div></div>
        <div class="tl-row"><div class="tl-label">设备/DMA/通道</div><div class="tl-cells" id="ioDevRow"></div></div>
      </div>
      <div class="io-legend">
        <span class="lg"><i class="sw" style="background:#F6BD16"></i>启=初始化</span>
        <span class="lg"><i class="sw" style="background:#FCE8E6;border:1px solid #C25450"></i>查=查询忙等</span>
        <span class="lg"><i class="sw" style="background:#5B8FF9"></i>传=CPU 搬运数据</span>
        <span class="lg"><i class="sw" style="background:#9270CA"></i>中=中断处理</span>
        <span class="lg"><i class="sw" style="background:#ECF5EE;border:1px solid #9CCFB0"></i>闲=可做其他工作</span>
        <span class="lg"><i class="sw" style="background:#5AD8A6"></i>工=设备侧在工作</span>
      </div>

      <div class="io-metrics">
        <div class="met"><div class="mv" id="metTick">1</div><div class="ml">当前时隙</div></div>
        <div class="met"><div class="mv" id="metBusy">0</div><div class="ml">累计 CPU 忙碌</div></div>
        <div class="met"><div class="mv" id="metFree">0</div><div class="ml">累计 CPU 可另用</div></div>
        <div class="met"><div class="mv" id="metWord">0 / 4</div><div class="ml">已搬字数</div></div>
      </div>
    </div>
  </div>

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
    <span class="time-info">时隙 <b id="timeCur">1</b> / <b id="timeTotal">1</b></span>
  </div>

  <div class="viz-stats">
    <div class="stats-title">本步状态说明</div>
    <div class="step-desc" id="stepDesc">点击播放或下一步开始演示。</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>控制方式</th><th>数据通路</th><th>CPU 介入</th><th>CPU 忙碌时隙</th><th>CPU 可另用时隙</th><th>效率评价</th></tr></thead>
        <tbody id="cmpBody"></tbody>
      </table>
    </div>
  </div>

  <div class="compare-area">
    <div class="stats-title">四种方式原理要点</div>
    <div class="compare-note">
      <div class="cn"><b>程序查询：</b>CPU 不断读状态寄存器忙等，且每个字都由 CPU 亲自搬运。接口简单，但 CPU 与设备串行工作，效率最低。</div>
      <div class="cn"><b>中断驱动：</b>设备准备好才发中断，设备准备期间 CPU 可并行工作；但每传一个字（字节）就中断一次，数据仍要经过 CPU。</div>
      <div class="cn ok"><b>DMA：</b>CPU 只设置首址/字数/方向并启动，整块数据由 DMA 控制器直接经总线送入主存，仅在结束时中断 CPU，适合块设备。</div>
      <div class="cn"><b>通道：</b>通道是专用处理器，可执行通道程序完成多块、多台设备的复杂 I/O，CPU 介入最少，大型系统效率最高。</div>
    </div>
  </div>
</div>
"""

BODIES["ch5-2"] = r"""
<style>
.sp-stage{border:1px solid var(--line);border-radius:10px;overflow:hidden;margin-bottom:16px}
.sp-head{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;padding:10px 16px;background:var(--bg);border-bottom:1px solid var(--line)}
.sp-phase{font-size:12px;color:var(--accent);font-weight:600}
.sp-body{padding:14px 16px;background:var(--paper)}
.sp-block-title{font-size:12px;font-weight:700;color:var(--ink-faint);letter-spacing:.05em;margin:2px 0 10px}
.sp-comps{display:grid;grid-template-columns:repeat(6,1fr);gap:6px;margin-bottom:16px}
.sp-comp{border:1px solid var(--line);border-radius:7px;padding:8px 4px;background:var(--bg);text-align:center;font-size:11.5px;color:var(--ink-faint);transition:.2s}
.sp-comp.active{border-color:var(--accent);background:var(--accent-soft);color:var(--accent-deep);font-weight:700;box-shadow:0 2px 8px rgba(31,92,153,.14)}
.sp-grid{display:grid;grid-template-columns:1.05fr .95fr 1fr;gap:12px}
.sp-col{border:1px solid var(--line);border-radius:9px;padding:12px;background:var(--bg)}
.sp-procs{display:flex;flex-direction:column;gap:8px}
.sp-proc{border:1px solid var(--line);border-radius:7px;padding:8px 10px;background:var(--paper);transition:.2s}
.sp-proc.waiting{border-color:#F6BD16;background:#FFFBF0}
.sp-proc.done{opacity:.62}
.sp-top{display:flex;align-items:center;gap:8px;margin-bottom:5px}
.sp-badge{width:24px;height:24px;border-radius:6px;background:#5B8FF9;color:#fff;font-weight:700;font-size:11px;display:inline-flex;align-items:center;justify-content:center;flex:0 0 24px}
.sp-badge.sm{width:20px;height:20px;flex-basis:20px;font-size:10px;border-radius:5px}
.sp-st{font-size:11px;color:var(--ink-soft)}
.sp-line{font-size:11.5px;color:var(--ink-faint);margin-bottom:6px}
.sp-line b{color:var(--ink-soft)}
.tag{font-size:10.5px;padding:1px 5px;border-radius:4px}
.tag.ok{background:#ECF5EE;color:#3E8E5A}
.tag.warn{background:#F6BD16;color:#6B4E00}
.sp-bar{height:5px;background:var(--bg);border-radius:3px;overflow:hidden}
.sp-bar-in{height:100%;background:#3E8E5A;transition:width .25s}
.sp-buffers{display:flex;flex-direction:column;gap:8px}
.sp-buf{border:1px dashed var(--line);border-radius:7px;padding:9px 10px;background:var(--paper);min-height:56px}
.sp-buf.used{border:1px solid #3E8E5A;background:#ECF5EE}
.btitle{font-size:11px;font-weight:700;color:var(--ink-faint);margin-bottom:6px}
.bjob{display:flex;align-items:center;gap:8px;font-size:12px;color:#2E6B44;font-weight:600}
.bempty{font-size:12px;color:var(--ink-faint);font-style:italic}
.well-item{display:flex;align-items:center;gap:8px;border:1px solid var(--line);border-radius:7px;padding:7px 9px;background:var(--paper);font-size:12px;color:var(--ink-soft);margin-bottom:7px;animation:qin .25s ease}
.wq{font-family:var(--mono);font-size:10.5px;color:var(--ink-faint)}
.well-empty{font-size:12px;color:var(--ink-faint);font-style:italic;padding:8px 0}
.printer-box{display:flex;align-items:center;gap:10px;border:2px dashed var(--line);border-radius:9px;padding:12px;background:var(--paper)}
.printer-box.busy{border:2px solid #C25450;background:#FDF3F2}
.printer-icon{width:42px;height:42px;border-radius:9px;background:var(--bg);display:flex;align-items:center;justify-content:center;font-size:22px;color:var(--ink-faint)}
.printer-box.busy .printer-icon{background:#C25450;color:#fff}
.printer-info{flex:1;min-width:0}
.pj{font-size:12px;color:var(--ink-soft);margin-bottom:7px;display:flex;align-items:center;gap:6px}
.printer-bar{height:7px;background:var(--bg);border-radius:4px;overflow:hidden}
.printer-bar-in{height:100%;background:#C25450;transition:width .25s}
.sp-metrics{display:flex;flex-wrap:wrap;gap:12px;margin-top:14px;font-size:12px;color:var(--ink-soft)}
.sp-metrics span b{color:var(--accent-deep);font-family:var(--mono)}
@media(max-width:860px){.sp-grid{grid-template-columns:1fr}.sp-comps{grid-template-columns:repeat(3,1fr)}}
</style>
<div class="panel viz-panel">
  <h2 class="sec">SPOOLing 假脱机打印 · 交互式动画演示</h2>
  <p class="viz-intro">打印机是典型的<strong>独占设备</strong>，一次只能服务一个进程。SPOOLing（假脱机）用磁盘上的输入井/输出井和内存缓冲区，配合输入进程/输出进程，把多个进程的打印请求排队，再依次真正输出到打印机。逐步观察请求如何入井排队、进程为何“以为自己已打印完”，从而理解<strong>独占设备变共享</strong>；还可切换单缓冲 / 双缓冲观察并行重叠。</p>

  <div class="viz-toolbar">
    <div class="algo-tabs" role="tablist">
      <button type="button" class="buf-tab on" data-buf="single">单缓冲</button>
      <button type="button" class="buf-tab" data-buf="double">双缓冲（并行重叠）</button>
    </div>
  </div>

  <div class="sp-stage">
    <div class="sp-head">
      <span class="policy-name" id="spPolicy">假脱机打印 · 单缓冲</span>
      <span class="sp-phase" id="spPhase">阶段：初始</span>
    </div>
    <div class="sp-body">
      <div class="sp-block-title">① SPOOLing 系统组成（高亮者为本步工作部件）</div>
      <div class="sp-comps">
        <div class="sp-comp" id="spCompInProc">输入进程</div>
        <div class="sp-comp" id="spCompInWell">输入井（磁盘）</div>
        <div class="sp-comp" id="spCompOutBuf">输出缓冲区</div>
        <div class="sp-comp" id="spCompOutProc">输出进程</div>
        <div class="sp-comp" id="spCompOutWell">输出井（磁盘）</div>
        <div class="sp-comp" id="spCompPrinter">打印机</div>
      </div>

      <div class="sp-grid">
        <div class="sp-col">
          <div class="sp-block-title">② 用户进程（各带一个打印作业）</div>
          <div class="sp-procs" id="spProcs"></div>
        </div>
        <div class="sp-col">
          <div class="sp-block-title">③ 内存 <span id="spBufMode">输出缓冲区 × 1</span></div>
          <div class="sp-buffers" id="spBuffers"></div>
          <div class="sp-block-title" style="margin-top:14px">④ 磁盘输出井（FIFO 队列）</div>
          <div class="sp-well" id="spWell"></div>
        </div>
        <div class="sp-col">
          <div class="sp-block-title">⑤ 物理打印机（独占设备）</div>
          <div class="printer-box" id="spPrinterBox"></div>
          <div class="sp-metrics"><span>已完成打印 <b id="spDone">0</b> / 3</span></div>
        </div>
      </div>
    </div>
  </div>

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
    <span class="time-info">已打印 <b id="timeCur">0</b> / <b id="timeTotal">3</b></span>
  </div>

  <div class="viz-stats">
    <div class="stats-title">本步状态说明</div>
    <div class="step-desc" id="stepDesc">点击播放或下一步开始演示。</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>进程</th><th>作业块数</th><th>提交请求</th><th>写入输出井</th><th>实际打印</th><th>当前状态</th></tr></thead>
        <tbody id="spStatBody"></tbody>
      </table>
    </div>
  </div>

  <div class="compare-area">
    <div class="stats-title">SPOOLing 原理要点</div>
    <div class="compare-note">
      <div class="cn"><b>组成：</b>输入井 / 输出井（磁盘）、输入缓冲区 / 输出缓冲区（内存）、输入进程与输出进程。输入进程把低速输入设备的数据预读入输入井；输出进程把输出井中的数据送低速输出设备。</div>
      <div class="cn ok"><b>独占变共享：</b>用户进程并不直接占用打印机，而是把打印数据假脱机写入输出井后立即继续运行，由输出进程统一排队、依次打印。每个进程都“以为”自己有一台打印机，逻辑上成为可共享的虚拟设备。</div>
      <div class="cn"><b>好处：</b>缓和 CPU 与低速 I/O 设备的速度矛盾；把独占设备改造成共享设备；实现虚拟设备，提高设备利用率与系统效率。</div>
      <div class="cn"><b>缓冲：</b>单缓冲时输出进程与打印机交替使用缓冲区；双缓冲时一方打印、另一方装入下一块，可重叠进行，进一步提高并行度。</div>
    </div>
  </div>
</div>
"""

BODIES["ch5-3"] = r"""
<style>
.dk-stage{border:1px solid var(--line);border-radius:10px;overflow:hidden;margin-bottom:16px}
.dk-headbar{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;padding:10px 16px;background:var(--bg);border-bottom:1px solid var(--line)}
.dk-headbar .val{font-size:13px;color:var(--ink-soft)}
.dk-headbar .val b{font-family:var(--mono);font-size:16px;color:var(--accent-deep)}
.dk-body{padding:14px 16px;background:var(--paper)}
.dk-block-title{font-size:12px;font-weight:700;color:var(--ink-faint);letter-spacing:.05em;margin:2px 0 10px}
.dk-track{position:relative;height:136px;margin:32px 24px 14px}
.dk-line{position:absolute;top:62px;left:0;right:0;height:6px;background:var(--line);border-radius:3px}
.dk-move{position:absolute;top:61px;height:8px;background:#C25450;opacity:.55;border-radius:4px;display:none;transition:left .3s,width .3s}
.dk-head{position:absolute;top:0;transform:translateX(-50%);text-align:center;z-index:5;transition:left .3s}
.dh-tri{display:block;color:var(--accent-deep);font-size:19px;line-height:1}
.dh-label{display:block;font-size:10px;color:var(--accent-deep);background:var(--accent-soft);border-radius:4px;padding:1px 5px;white-space:nowrap;margin-top:2px}
.dk-mark{position:absolute;top:0;transform:translateX(-50%);width:0;height:0}
.dm-dot{position:absolute;top:56px;left:-6px;width:12px;height:12px;border-radius:50%;background:#F6BD16;border:2px solid #fff;box-shadow:0 0 0 1px #F6BD16;transition:.2s}
.dk-mark.done .dm-dot{background:#3E8E5A;box-shadow:0 0 0 1px #3E8E5A}
.dk-mark.target .dm-dot{background:#C25450;box-shadow:0 0 0 2px #C25450;transform:scale(1.35)}
.dm-label{position:absolute;top:26px;left:-17px;width:34px;text-align:center;font-family:var(--mono);font-size:10.5px;color:var(--ink-faint)}
.dm-label.low{top:80px}
.dk-axis{display:flex;justify-content:space-between;font-family:var(--mono);font-size:10.5px;color:var(--ink-faint);margin:0 24px 12px}
.dk-seq{margin-bottom:12px}
.dk-chip{display:inline-block;border:1px solid var(--line);border-radius:6px;padding:4px 8px;margin:0 5px 6px 0;font-family:var(--mono);font-size:12px;color:var(--ink-soft);background:var(--bg);transition:.2s}
.dk-chip.done{background:#ECF5EE;border-color:#9CCFB0;color:#3E8E5A}
.dk-chip.target{background:#FDF3F2;border-color:#C25450;color:#C25450;font-weight:700}
.dk-order{background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:9px 12px;min-height:36px;font-size:12px;color:var(--ink-soft);line-height:1.9}
.dk-order-item{display:inline-block;margin-right:12px;font-family:var(--mono)}
.dk-order-empty{color:var(--ink-faint);font-style:italic}
.dk-metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:14px}
.dk-metrics .met .mv{font-size:18px}
.tag-best{font-size:10px;background:#ECF5EE;color:#3E8E5A;border-radius:4px;padding:1px 5px}
.viz-table tr.cur td{background:var(--accent-soft);color:var(--accent-deep)}
.dk-bars{margin-top:6px}
.dk-bar-row{display:flex;align-items:center;gap:10px;margin-bottom:6px;font-size:11.5px;color:var(--ink-soft)}
.dk-bar-name{width:56px;flex:0 0 56px;font-family:var(--mono);font-weight:700}
.dk-bar-track{flex:1;background:var(--bg);border-radius:4px;height:10px;overflow:hidden}
.dk-bar-fill{display:block;height:100%;background:#B9C6D4;transition:width .3s}
.dk-bar-fill.on{background:var(--accent)}
.dk-bar-val{width:34px;text-align:right;font-family:var(--mono);color:var(--ink-soft)}
@media(max-width:760px){.dk-metrics{grid-template-columns:repeat(2,1fr)}.dk-track{margin-left:10px;margin-right:10px}}
</style>
<div class="panel viz-panel">
  <h2 class="sec">磁盘调度算法 · 交互式动画演示</h2>
  <p class="viz-intro">磁头在磁道上来回移动寻找请求，移动距离越短效率越高。给定同一组请求（98、183、37、122、14、124、65、67）与初始磁头位置 53、磁道范围 0~199，分别用 <strong>FCFS、SSTF、SCAN、C-SCAN、LOOK</strong> 逐步动画演示磁头移动和服务次序，实时累计移动磁道数，最后精确比较各算法的总移动距离。</p>

  <div class="viz-toolbar">
    <div class="algo-tabs" role="tablist">
      <button type="button" class="algo-tab on" data-algo="fcfs">FCFS 先来先服务</button>
      <button type="button" class="algo-tab" data-algo="sstf">SSTF 最短寻找时间</button>
      <button type="button" class="algo-tab" data-algo="scan">SCAN 电梯</button>
      <button type="button" class="algo-tab" data-algo="cscan">C-SCAN 单向循环</button>
      <button type="button" class="algo-tab" data-algo="look">LOOK 提前回头</button>
    </div>
  </div>

  <div class="dk-stage">
    <div class="dk-headbar">
      <span class="policy-name" id="dkPolicy">FCFS 先来先服务</span>
      <span class="val">当前磁道 <b id="dkHeadVal">53</b>　移动方向 <b id="dkDirVal">—</b></span>
    </div>
    <div class="dk-body">
      <div class="dk-block-title">① 磁头在磁道上的移动（红条=本次移动轨迹，绿点=已服务，黄点=待服务，红点=当前目标）</div>
      <div class="dk-track">
        <div class="dk-line"></div>
        <div class="dk-move" id="dkMove"></div>
        <div class="dk-head" id="dkHead"><span class="dh-tri">▼</span><span class="dh-label">磁头</span></div>
        <div id="dkMarkers"></div>
      </div>
      <div class="dk-axis"><span>0</span><span>磁道号（0 ~ 199）</span><span>199</span></div>

      <div class="dk-block-title">② 请求序列（共 8 个，SCAN / C-SCAN 会走到端点或回绕）</div>
      <div class="dk-seq" id="dkSeq"></div>

      <div class="dk-block-title">③ 已服务次序</div>
      <div class="dk-order" id="dkOrder"></div>

      <div class="dk-metrics">
        <div class="met"><div class="mv" id="metStepMove">0</div><div class="ml">本次移动磁道</div></div>
        <div class="met"><div class="mv" id="metTotalMove">0</div><div class="ml">累计移动磁道</div></div>
        <div class="met"><div class="mv" id="metServed">0 / 8</div><div class="ml">已服务请求</div></div>
        <div class="met"><div class="mv" id="metDir">—</div><div class="ml">移动方向</div></div>
      </div>
    </div>
  </div>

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
    <span class="time-info">本次 <b id="timeCur">0</b> / 累计 <b id="timeTotal">0</b></span>
  </div>

  <div class="viz-stats">
    <div class="stats-title">本步状态说明</div>
    <div class="step-desc" id="stepDesc">点击播放或下一步开始演示。</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>调度算法</th><th>服务次序</th><th>总移动磁道数</th><th>特点</th></tr></thead>
        <tbody id="dkCmpBody"></tbody>
      </table>
    </div>
    <div class="dk-bars" id="dkBars"></div>
  </div>

  <div class="compare-area">
    <div class="stats-title">算法要点</div>
    <div class="compare-note">
      <div class="cn"><b>FCFS：</b>按请求到达顺序服务，公平简单；但相邻请求可能相隔很远，本例总移动 640，效率最差。</div>
      <div class="cn"><b>SSTF：</b>每次选离磁头最近的请求，局部最优，本例仅移动 236；但远处请求可能长期得不到服务（饥饿）。</div>
      <div class="cn"><b>SCAN：</b>像电梯一样来回扫描，走到端点再反向；兼顾公平与效率，本例 331。</div>
      <div class="cn"><b>C-SCAN：</b>只在一个方向服务，到端点后直接回绕到另一端，各位置响应时间更均匀，本例 382。</div>
      <div class="cn"><b>LOOK：</b>在当前方向最后一个请求处立即回头，无需走到端点，本例 299，比 SCAN 更省。</div>
    </div>
  </div>
</div>
"""
