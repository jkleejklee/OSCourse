# -*- coding: utf-8 -*-
"""可视化演示页正文分片：ch1-1 / ch1-2 / ch1-3。样式内嵌在各片段开头。"""

BODIES = {}

BODIES["ch1-1"] = r"""
<style>
/* ===== ch1-1 私有样式 ===== */
.feat-stage{padding:14px 16px}
.f-dual{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.f-sub{background:var(--paper);border:1px solid var(--line);border-radius:9px;padding:12px}
.f-sub .col-title{margin-bottom:10px}
.f-cpu{border:2px solid var(--line);border-radius:9px;min-height:56px;display:flex;align-items:center;justify-content:center;background:var(--bg);font-size:13px;color:var(--ink-faint)}
.f-cpu.busy{border-color:var(--accent);background:var(--accent-soft);color:var(--accent-deep);font-weight:700}
.f-gantt{display:flex;height:30px;margin-top:10px;border-radius:5px;overflow:hidden;background:var(--bg)}
.f-gseg{height:30px;display:flex;align-items:center;justify-content:center;color:#fff;font-size:11px;font-weight:700;border-right:2px solid #fff;min-width:18px;transition:width .3s}
.f-prog{display:flex;align-items:center;gap:9px;margin-bottom:9px}
.f-badge{width:28px;height:28px;border-radius:7px;color:#fff;font-weight:700;font-size:12px;display:flex;align-items:center;justify-content:center;flex:0 0 28px}
.f-badge.dim{opacity:.45}
.f-pname{width:26px;font-size:12px;font-weight:600;color:var(--ink-soft)}
.f-bar{flex:1;height:13px;background:var(--bg);border-radius:7px;overflow:hidden;position:relative}
.f-fill{height:100%;border-radius:7px;transition:width .3s}
.f-pct{width:38px;text-align:right;font-size:11.5px;color:var(--ink-faint);font-family:var(--mono)}
.f-queue{font-size:12px;color:var(--ink-soft);margin-top:10px;padding-top:9px;border-top:1px dashed var(--line)}
.f-queue b{color:var(--accent-deep)}
.f-hint{font-size:12px;color:var(--ink-faint);line-height:1.6}

.f-share-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:12px}
.f-res{background:var(--paper);border:2px solid var(--line);border-radius:9px;padding:12px;transition:.2s}
.f-res.hold{border-color:#3E8E5A;background:var(--ok-bg)}
.f-res.wait{border-color:#E8A33D;background:var(--warn-bg)}
.f-res-title{font-size:13px;font-weight:700;color:var(--accent-deep);margin-bottom:8px}
.f-tag{display:inline-block;padding:4px 9px;border-radius:6px;font-size:11.5px;margin:2px;background:var(--bg);color:var(--ink-soft);border:1px solid var(--line)}
.f-tag.hot{background:var(--accent);color:#fff;border-color:var(--accent)}
.f-tag.vhot{background:#3E8E5A;color:#fff;border-color:#3E8E5A}
.f-procs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}
.f-pr{background:var(--paper);border:1px solid var(--line);border-radius:8px;padding:8px 10px;font-size:12px;min-width:112px;color:var(--ink-soft)}
.f-pr b{color:var(--ink)}
.f-st{display:inline-block;padding:1px 6px;border-radius:5px;font-size:11px;margin-top:4px;background:var(--bg)}
.f-st.run{background:var(--accent-soft);color:var(--accent-deep)}
.f-st.wait{background:var(--warn-bg);color:#A96A17}
.f-st.done{background:var(--ok-bg);color:#3E8E5A}
.f-log{font-size:12px;color:var(--ink-soft);background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:10px 12px;line-height:1.9;min-height:56px;max-height:104px;overflow:auto}
.f-log .lg{color:var(--accent-deep);font-family:var(--mono);margin-right:6px}

.f-virt-top{margin-bottom:12px}
.f-spaces{display:flex;gap:12px;flex-wrap:wrap;margin-top:8px}
.f-vsp{flex:1;min-width:230px;background:var(--paper);border:1px solid var(--line);border-radius:9px;padding:10px 12px}
.f-vsp-h{font-size:12.5px;font-weight:700;color:var(--accent-deep);margin-bottom:8px}
.f-vpages{display:flex;gap:6px;flex-wrap:wrap}
.f-vp{width:46px;height:40px;border:1px solid var(--line);border-radius:6px;background:var(--bg);display:flex;align-items:center;justify-content:center;font-size:11px;color:var(--ink-soft);position:relative}
.f-vp.on{border-color:var(--accent);background:var(--accent-soft);color:var(--accent-deep);font-weight:700;box-shadow:0 0 0 2px rgba(31,92,153,.12)}
.f-vp.miss{border-color:#C25450;background:#FBEFEF;color:#C25450}
.f-vp small{position:absolute;bottom:1px;font-size:9px;color:var(--ink-faint)}
.f-virt-bot{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.f-vcol{background:var(--paper);border:1px solid var(--line);border-radius:9px;padding:10px 12px}
.f-maps{display:flex;flex-direction:column;gap:5px;min-height:70px}
.f-map{display:flex;align-items:center;gap:8px;font-size:11.5px;background:var(--bg);border-radius:6px;padding:5px 8px;color:var(--ink-soft)}
.f-map.hit{border-left:3px solid #3E8E5A}
.f-map.miss{border-left:3px solid #C25450}
.f-map .arw{color:var(--accent);font-weight:700}
.f-frames{display:grid;grid-template-columns:repeat(6,1fr);gap:6px;margin:8px 0}
.f-fr{border:1px solid var(--line);border-radius:6px;min-height:44px;background:var(--bg);display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:11px;color:var(--ink-faint);padding:3px;transition:.2s}
.f-fr.on{border-color:#3E8E5A;background:var(--ok-bg);color:#3E8E5A;font-weight:700;box-shadow:0 0 0 2px rgba(62,142,90,.12)}
.f-fr.evict{border-color:#C25450;background:#FBEFEF;color:#C25450}
.f-fr b{font-size:10.5px;font-family:var(--mono)}
.f-disk{display:flex;gap:5px;flex-wrap:wrap;min-height:30px}
.f-dk{border:1px dashed var(--line);border-radius:5px;padding:3px 7px;font-size:10.5px;color:var(--ink-faint);background:var(--bg)}
.f-dk.on{border-style:solid;border-color:var(--accent);color:var(--accent-deep);background:var(--accent-soft);font-weight:700}
.f-addr{margin-top:10px;font-size:12.5px;color:var(--accent-deep);background:var(--accent-soft);border-radius:7px;padding:8px 12px;font-family:var(--mono)}

.f-async-top{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px;margin-bottom:12px}
.f-abox{background:var(--paper);border:1px solid var(--line);border-radius:9px;padding:10px 12px;min-height:66px}
.f-abox .col-title{margin-bottom:7px}
.f-abig{font-size:13px;color:var(--ink-soft)}
.f-abig.act{color:var(--accent-deep);font-weight:700}
.f-aproc{display:flex;align-items:center;gap:9px;background:var(--paper);border:1px solid var(--line);border-radius:8px;padding:7px 10px;margin-bottom:7px;font-size:12px}
.f-aproc .nm{width:26px;font-weight:700;color:#fff;border-radius:6px;height:26px;display:flex;align-items:center;justify-content:center;font-size:11.5px}
.f-aproc .mini{flex:1;height:10px;background:var(--bg);border-radius:5px;overflow:hidden}
.f-aproc .mini i{display:block;height:100%;background:#5B8FF9;transition:width .3s}
.f-aproc .lb{width:70px;text-align:right;color:var(--ink-faint);font-size:11px}
.f-trow{display:flex;align-items:center;gap:4px;margin-bottom:5px}
.f-tlabel{width:34px;font-size:11px;color:var(--ink-soft);font-weight:700;flex:0 0 34px}
.f-cell{width:18px;height:17px;border-radius:3px;flex:0 0 18px;background:var(--bg);border:1px solid var(--line)}
.f-cell.run{background:#5B8FF9;border-color:#5B8FF9}
.f-cell.ready{background:#F6BD16;border-color:#F6BD16}
.f-cell.block{background:#9270CA;border-color:#9270CA}
.f-cell.io{background:#5AD8A6;border-color:#5AD8A6}
.f-cell.done{background:#CBD5E0;border-color:#CBD5E0}
.f-legend{display:flex;gap:12px;flex-wrap:wrap;font-size:11px;color:var(--ink-faint);margin-top:6px}
.f-legend i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:3px;vertical-align:-1px}
@media(max-width:820px){.f-dual,.f-share-grid,.f-virt-bot,.f-async-top{grid-template-columns:1fr}}
</style>
<div class="panel viz-panel">
  <h2 class="sec">操作系统的基本概念与特征 · 交互式动画演示</h2>
  <p class="viz-intro">操作系统是管理软硬件资源、组织工作流程并为用户提供接口的系统软件。它有四个基本特征：<strong>并发、共享、虚拟、异步</strong>。下面切换四个视角逐步观察——单 CPU 上多进程"微观交替、宏观同时"；打印机互斥共享与文件同时共享；私有虚拟地址空间与请求调页；以及由中断驱动、走走停停却结果确定的异步推进。</p>

  <div class="viz-toolbar">
    <div class="algo-tabs" role="tablist">
      <button type="button" class="algo-tab on" data-mode="concur">① 并发</button>
      <button type="button" class="algo-tab" data-mode="share">② 共享</button>
      <button type="button" class="algo-tab" data-mode="virt">③ 虚拟</button>
      <button type="button" class="algo-tab" data-mode="async">④ 异步</button>
    </div>
    <span class="viz-note" style="margin:0">切换视角会重新生成动画，点击播放观察状态逐步变化。</span>
  </div>

  <div class="viz-stage">
    <div class="stage-head">
      <span class="policy-name" id="stageTitle">并发 · 单 CPU 多进程</span>
      <span class="clock">t = <b id="clock">0</b></span>
    </div>

    <!-- ① 并发 -->
    <div id="stageConcur" class="feat-stage">
      <div class="f-dual">
        <div class="f-sub">
          <div class="col-title">宏观视图 · 三个程序都在向前推进</div>
          <div id="concurMacro"></div>
          <div class="f-hint" style="margin-top:8px">从一段时间看，三个程序"同时"在跑——这就是并发。</div>
        </div>
        <div class="f-sub">
          <div class="col-title">微观视图 · 任一瞬间只有一个进程占用 CPU</div>
          <div class="f-cpu" id="concurCpu">CPU 空闲</div>
          <div class="f-gantt" id="concurGantt"></div>
          <div class="f-queue">就绪队列：<b id="concurQueue">—</b></div>
          <div class="f-hint" style="margin-top:6px">放大到某一时刻，CPU 上只有一个进程——并发并非并行。</div>
        </div>
      </div>
    </div>

    <!-- ② 共享 -->
    <div id="stageShare" class="feat-stage" hidden>
      <div class="f-share-grid">
        <div class="f-res" id="sharePrinter">
          <div class="f-res-title">打印机 · 互斥共享（临界资源）</div>
          <div class="f-hint">同一时刻只允许一个进程使用</div>
        </div>
        <div class="f-res" id="shareFile">
          <div class="f-res-title">只读文件 · 同时共享</div>
          <div class="f-hint">同一时刻允许多个进程同时读取</div>
        </div>
      </div>
      <div class="col-title">各进程状态</div>
      <div id="shareProcs" class="f-procs"></div>
      <div class="col-title">资源访问记录</div>
      <div id="shareLog" class="f-log"></div>
    </div>

    <!-- ③ 虚拟 -->
    <div id="stageVirt" class="feat-stage" hidden>
      <div class="f-virt-top">
        <div class="col-title">进程私有虚拟地址空间（各自完整、连续，互不干扰）</div>
        <div id="virtSpaces" class="f-spaces"></div>
      </div>
      <div class="f-virt-bot">
        <div class="f-vcol">
          <div class="col-title">页表 · 地址转换结果</div>
          <div id="virtTables" class="f-maps"></div>
        </div>
        <div class="f-vcol">
          <div class="col-title">物理内存 · 6 个页框（由所有进程共享）</div>
          <div id="virtFrames" class="f-frames"></div>
          <div class="col-title" style="margin:0 0 6px">磁盘交换区（存放暂时不用的页）</div>
          <div id="virtDisk" class="f-disk"></div>
        </div>
      </div>
      <div class="f-addr" id="virtAddr">访问：等待开始……</div>
    </div>

    <!-- ④ 异步 -->
    <div id="stageAsync" class="feat-stage" hidden>
      <div class="f-async-top">
        <div class="f-abox"><div class="col-title">CPU</div><div class="f-abig" id="asyncCpu">空闲</div></div>
        <div class="f-abox"><div class="col-title">I/O 设备</div><div class="f-abig" id="asyncIo">空闲</div></div>
        <div class="f-abox"><div class="col-title">事件 / 中断</div><div class="f-abig" id="asyncEvent">—</div></div>
      </div>
      <div id="asyncProcs"></div>
      <div class="col-title">状态轨迹（每列 = 一个时间单位；走走停停即为异步性）</div>
      <div id="asyncTrack" class="f-trow" style="display:block;overflow-x:auto"></div>
      <div class="f-legend">
        <span><i style="background:#5B8FF9"></i>运行</span><span><i style="background:#F6BD16"></i>就绪</span>
        <span><i style="background:#9270CA"></i>阻塞</span><span><i style="background:#5AD8A6"></i>I/O</span>
        <span><i style="background:#CBD5E0"></i>完成</span>
      </div>
      <button type="button" class="ctrl-btn" id="btnAlt" style="margin-top:10px;width:auto;padding:0 12px;gap:6px" title="改变就绪进程的选择次序">↻ 换一种调度次序再跑一次（结果相同、时序不同）</button>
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
    <span class="time-info">t = <b id="timeCur">0</b> / <b id="timeTotal">0</b></span>
  </div>

  <div class="viz-stats">
    <div class="stats-title">本步状态说明</div>
    <div class="step-desc" id="stepDesc">点击播放或下一步开始演示。</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>对象</th><th>当前状态</th><th>进度 / 数值</th><th>说明</th></tr></thead>
        <tbody id="statBody"></tbody>
      </table>
    </div>
  </div>

  <div class="compare-area">
    <div class="stats-title">四大特征对照</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>特征</th><th>含义</th><th>本演示中的体现</th></tr></thead>
        <tbody>
          <tr><td><strong>并发</strong></td><td>同一时间间隔内多个程序都在运行；单 CPU 上微观交替、宏观同时</td><td>三个进程轮换占用 CPU，进度条同时增长</td></tr>
          <tr><td><strong>共享</strong></td><td>系统中的资源供多个进程共同使用：互斥共享与同时共享</td><td>打印机一次一个进程；只读文件可被多个进程同读</td></tr>
          <tr><td><strong>虚拟</strong></td><td>把物理实体映射为多个逻辑对象，或扩充逻辑容量</td><td>私有连续虚存 + 页表映射到离散页框，缺页时请求调入</td></tr>
          <tr><td><strong>异步</strong></td><td>进程以不可预知的速度推进、走走停停，但结果确定</td><td>I/O 阻塞与中断唤醒造成不同时间线，最终进度一致</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</div>
"""

BODIES["ch1-2"] = r"""
<style>
/* ===== ch1-2 私有样式 ===== */
.e-track{display:flex;align-items:stretch;gap:0;overflow-x:auto;padding:6px 0 12px}
.e-node{flex:1;min-width:118px;position:relative;text-align:center;padding:0 4px;cursor:pointer}
.e-node:not(:last-child)::after{content:"";position:absolute;top:22px;left:calc(50% + 18px);right:calc(-50% + 18px);height:2px;background:var(--line);z-index:0}
.e-node.done:not(:last-child)::after{background:#3E8E5A}
.e-dot{width:44px;height:44px;border-radius:50%;margin:0 auto 8px;background:var(--paper);border:2px solid var(--line);display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;color:var(--ink-faint);position:relative;z-index:1;transition:.3s}
.e-node.done .e-dot{background:#ECF5EE;border-color:#3E8E5A;color:#3E8E5A}
.e-node.now .e-dot{background:var(--accent);border-color:var(--accent);color:#fff;box-shadow:0 0 0 5px rgba(31,92,153,.14)}
.e-node.mid .e-dot{background:var(--warn-bg);border-color:#E8A33D;color:#A96A17}
.e-name{font-size:12.5px;font-weight:600;color:var(--ink-soft)}
.e-node.now .e-name{color:var(--accent-deep);font-weight:800}
.e-year{font-size:11px;color:var(--ink-faint);margin-top:2px}

.e-hero{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin-bottom:12px}
.e-hero-h{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:6px}
.e-hero-t{font-size:17px;font-weight:800;color:var(--accent-deep)}
.e-hero-y{font-size:12px;color:var(--ink-faint)}
.e-hero-d{font-size:13px;color:var(--ink-soft);line-height:1.75}
.e-badges{display:flex;gap:6px;flex-wrap:wrap;margin-top:10px}
.e-badge{font-size:11.5px;padding:4px 9px;border-radius:6px;background:var(--accent-soft);color:var(--accent-deep);border:1px solid #CFE2F3}
.e-badge.warn{background:var(--warn-bg);color:#A96A17;border-color:#F0D3A3}

.e-metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:12px}
.e-m{background:var(--paper);border:1px solid var(--line);border-radius:9px;padding:10px 12px}
.e-m-k{font-size:11.5px;color:var(--ink-faint)}
.e-m-v{font-size:19px;font-weight:800;color:var(--accent-deep);font-family:var(--mono);margin:3px 0}
.e-m-d{font-size:10.5px;color:var(--ink-faint)}

.e-cpuwrap{background:var(--paper);border:1px solid var(--line);border-radius:9px;padding:12px 14px;margin-bottom:12px}
.e-cpubar{display:flex;height:30px;border-radius:6px;overflow:hidden;margin-top:8px;background:var(--bg)}
.e-cseg{height:30px;display:flex;align-items:center;justify-content:center;color:#fff;font-size:11px;font-weight:700;transition:width .4s;min-width:0;overflow:hidden;white-space:nowrap}
.e-idle{background:repeating-linear-gradient(45deg,#E2E7EE,#E2E7EE 6px,#F0F3F7 6px,#F0F3F7 12px);color:var(--ink-faint)}
.e-user{background:#5B8FF9}
.e-sys{background:#5AD8A6}
.e-cpulegend{display:flex;gap:16px;font-size:11.5px;color:var(--ink-faint);margin-top:8px;flex-wrap:wrap}
.e-cpulegend i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:4px;vertical-align:-1px}
@media(max-width:820px){.e-metrics{grid-template-columns:repeat(2,1fr)}}
</style>
<div class="panel viz-panel">
  <h2 class="sec">操作系统的发展与分类 · 交互式动画演示</h2>
  <p class="viz-intro">操作系统随硬件与应用需求逐步演进：为克服人工低效出现<strong>批处理</strong>，为提高资源利用率出现<strong>多道程序</strong>，为获得交互能力出现<strong>分时系统</strong>，为满足及时响应出现<strong>实时系统</strong>。点击播放，沿时间轴逐阶段演进，观察 CPU 时间构成与各项指标如何变化。</p>

  <div class="viz-stage">
    <div class="stage-head">
      <span class="policy-name" id="stageTitle">演进阶段：手工操作</span>
      <span class="clock">阶段 <b id="clock">1</b> / 5</span>
    </div>
    <div style="padding:12px 16px 0">
      <div id="evoTrack" class="e-track"></div>
      <div class="e-hero">
        <div class="e-hero-h"><span class="e-hero-t" id="evoName">手工操作</span><span class="e-hero-y" id="evoYear">1940 年代</span></div>
        <div class="e-hero-d" id="evoDesc"></div>
        <div class="e-badges" id="evoBadges"></div>
      </div>
      <div class="e-metrics" id="metricGrid"></div>
      <div class="e-cpuwrap">
        <div class="col-title" style="margin:0">CPU 时间构成（利用率 = 非空闲部分）</div>
        <div class="e-cpubar" id="cpuBar"></div>
        <div class="e-cpulegend">
          <span><i style="background:#5B8FF9"></i>用户程序运行</span>
          <span><i style="background:#5AD8A6"></i>系统管理开销</span>
          <span><i class="e-idle" style="background:#E2E7EE"></i>空闲等待</span>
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
    <span class="time-info">阶段 <b id="timeCur">1</b> / <b id="timeTotal">5</b></span>
  </div>

  <div class="viz-stats">
    <div class="stats-title">本步状态说明</div>
    <div class="step-desc" id="stepDesc">点击播放或下一步，开始演进。</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>指标</th><th>当前值</th><th>含义</th></tr></thead>
        <tbody id="statBody"></tbody>
      </table>
    </div>
  </div>

  <div class="compare-area">
    <div class="stats-title">五种典型操作系统对照</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>阶段</th><th>出现动因</th><th>CPU 利用率</th><th>交互性</th><th>道数</th><th>关键特征</th></tr></thead>
        <tbody>
          <tr><td><strong>手工操作</strong></td><td>无系统，人工装带</td><td>极低</td><td>无</td><td>1</td><td>独占机器，人机矛盾突出</td></tr>
          <tr><td><strong>单道批处理</strong></td><td>减少人工干预</td><td>较低</td><td>无</td><td>1</td><td>自动串行，I/O 时 CPU 空闲</td></tr>
          <tr><td><strong>多道批处理</strong></td><td>I/O 期间 CPU 空闲</td><td>高</td><td>无</td><td>多道</td><td>宏观并行、微观串行，资源利用率高</td></tr>
          <tr><td><strong>分时系统</strong></td><td>需要人机交互</td><td>较高</td><td>强（秒级）</td><td>多道</td><td>时间片轮转，多路性、独立性、及时性</td></tr>
          <tr><td><strong>实时系统</strong></td><td>需要及时响应与高可靠</td><td>高</td><td>极强（毫秒/微秒级）</td><td>多道</td><td>截止时间保证，可靠性第一</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</div>
"""

BODIES["ch1-3"] = r"""
<style>
/* ===== ch1-3 私有样式 ===== */
.s-top{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px;margin-bottom:12px}
.s-box{background:var(--paper);border:1px solid var(--line);border-radius:9px;padding:10px 12px;min-height:70px}
.s-box.kern{border-color:var(--accent);background:var(--accent-soft)}
.s-box .col-title{margin-bottom:6px}
.s-big{font-family:var(--mono);font-size:16px;font-weight:800;color:var(--ink-soft)}
.s-big.u{color:#3E8E5A}
.s-big.k{color:var(--accent-deep)}
.s-sub{font-size:11px;color:var(--ink-faint);margin-top:4px}

.s-flow{display:flex;align-items:stretch;gap:0;overflow-x:auto;padding:8px 0 14px}
.s-step{flex:1;min-width:92px;text-align:center;position:relative;padding:0 3px}
.s-step:not(:last-child)::after{content:"";position:absolute;top:17px;left:calc(50% + 16px);right:calc(-50% + 16px);height:2px;background:var(--line);z-index:0}
.s-step.past:not(:last-child)::after{background:var(--accent)}
.s-dot{width:34px;height:34px;border-radius:50%;margin:0 auto 6px;background:var(--paper);border:2px solid var(--line);color:var(--ink-faint);display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800;position:relative;z-index:1;transition:.3s}
.s-step.past .s-dot{background:var(--accent-soft);border-color:var(--accent);color:var(--accent-deep)}
.s-step.now .s-dot{background:var(--accent);border-color:var(--accent);color:#fff;box-shadow:0 0 0 5px rgba(31,92,153,.14)}
.s-step .s-lb{font-size:11.5px;color:var(--ink-soft);line-height:1.4}
.s-step.now .s-lb{color:var(--accent-deep);font-weight:800}

.s-mid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:12px}
.s-panel{background:var(--paper);border:1px solid var(--line);border-radius:9px;padding:11px 13px;min-height:110px}
.s-panel.kern{border-color:var(--accent)}
.s-panel .col-title{margin-bottom:8px}
.s-stack{display:flex;flex-direction:column-reverse;gap:4px;min-height:46px}
.s-item{border:1px solid var(--line);border-radius:5px;background:var(--bg);padding:4px 8px;font-size:11px;color:var(--ink-soft);font-family:var(--mono);animation:sin .25s ease}
@keyframes sin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.s-item.new{background:var(--accent-soft);border-color:var(--accent);color:var(--accent-deep);font-weight:700}
.s-empty{font-size:11px;color:var(--ink-faint);font-style:italic}
.s-reg{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
.s-chip{font-family:var(--mono);font-size:11px;background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:4px 8px;color:var(--ink-soft)}
.s-chip b{color:var(--accent-deep)}
.s-intbox{background:var(--warn-bg);border:1px solid #F0D3A3;border-radius:9px;padding:10px 13px;font-size:12.5px;color:#8A5A12;line-height:1.7;margin-bottom:12px}
.s-intbox b{color:#A96A17}
@media(max-width:820px){.s-top,.s-mid{grid-template-columns:1fr}}
</style>
<div class="panel viz-panel">
  <h2 class="sec">程序运行环境 · 交互式动画演示</h2>
  <p class="viz-intro">用户程序运行在<strong>用户态</strong>，不能直接访问系统资源；当需要操作系统服务时，通过<strong>系统调用（访管指令 / trap）</strong>陷入内核，由硬件自动保存现场并切换到<strong>内核态</strong>，执行服务例程后再恢复返回。外设事件则通过<strong>中断</strong>触发类似的保存—处理—返回流程。切换两个场景逐步观察 CPU 状态、程序计数器 PC 与用户栈 / 内核栈的变化。</p>

  <div class="viz-toolbar">
    <div class="algo-tabs" role="tablist">
      <button type="button" class="algo-tab on" data-scene="syscall">场景一 · 系统调用 read（含阻塞与唤醒）</button>
      <button type="button" class="algo-tab" data-scene="intr">场景二 · 时钟中断响应</button>
    </div>
  </div>

  <div class="viz-stage">
    <div class="stage-head">
      <span class="policy-name" id="stageTitle">场景：系统调用 read()</span>
      <span class="clock">流程节点 <b id="clock">1</b></span>
    </div>
    <div style="padding:12px 16px 0">
      <div class="s-top">
        <div class="s-box" id="modeBox"><div class="col-title">CPU 当前状态</div><div class="s-big u" id="cpuMode">用户态</div><div class="s-sub" id="modeSub">只能执行非特权指令</div></div>
        <div class="s-box"><div class="col-title">程序计数器 PC / 当前指令</div><div class="s-big" id="pcVal">0x0800</div><div class="s-sub" id="instrVal">—</div></div>
        <div class="s-box"><div class="col-title">程序状态字 PSW / 中断屏蔽</div><div class="s-big" id="pswVal">用户态</div><div class="s-sub" id="irqVal">开中断</div></div>
      </div>
      <div class="col-title">执行流程（点击节点可跳转到对应步骤）</div>
      <div id="flowTrack" class="s-flow"></div>
      <div class="s-mid">
        <div class="s-panel"><div class="col-title">用户栈（用户态）</div><div class="s-stack" id="userStack"></div></div>
        <div class="s-panel kern"><div class="col-title">内核栈（核心栈）</div><div class="s-stack" id="kernelStack"></div></div>
      </div>
      <div class="s-reg">
        <span class="s-chip">调用号 <b id="regNo">—</b></span>
        <span class="s-chip">参数 <b id="regArg">—</b></span>
        <span class="s-chip">返回值 <b id="regRet">—</b></span>
        <span class="s-chip">中断源 <b id="irqSrc">—</b></span>
      </div>
      <div class="s-intbox" id="intBox" style="margin-top:12px">—</div>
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
    <span class="time-info">节点 <b id="timeCur">1</b> / <b id="timeTotal">1</b></span>
  </div>

  <div class="viz-stats">
    <div class="stats-title">本步状态说明</div>
    <div class="step-desc" id="stepDesc">点击播放或下一步，观察陷入内核与返回的完整过程。</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>项目</th><th>当前值</th><th>说明</th></tr></thead>
        <tbody id="statBody"></tbody>
      </table>
    </div>
  </div>

  <div class="compare-area">
    <div class="stats-title">系统调用与中断的对照</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>比较项</th><th>系统调用（软中断 / 陷入）</th><th>中断（外中断）</th></tr></thead>
        <tbody>
          <tr><td>触发方式</td><td>执行访管指令 trap，由用户程序主动发出</td><td>由 CPU 外部设备异步发出</td></tr>
          <tr><td>发生时刻</td><td>由指令决定，可预期</td><td>随机，与当前指令无关</td></tr>
          <tr><td>状态切换</td><td>用户态 → 内核态 → 用户态</td><td>用户态（或内核态）→ 内核态 → 原状态</td></tr>
          <tr><td>保存现场</td><td>硬件自动保存 PC/PSW 等，必要时软件保存通用寄存器</td><td>硬件中断隐指令保存断点与程序状态，软件保存通用寄存器</td></tr>
          <tr><td>返回方式</td><td>执行中断返回指令回到 trap 的下一条指令</td><td>执行中断返回指令回到被中断程序继续执行</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</div>
"""
