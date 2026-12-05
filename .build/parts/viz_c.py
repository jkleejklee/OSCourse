# -*- coding: utf-8 -*-
"""可视化演示页正文：ch2-4 死锁（银行家算法）、ch3-1 内存管理基础（地址转换）、ch3-2 虚拟内存（页面置换）。"""

BODIES = {}

BODIES["ch2-4"] = r"""
<style>
.bk-viz .bk-kv{display:flex;flex-wrap:wrap;gap:10px;margin:10px 0 2px}
.bk-viz .bk-kv>div{background:var(--paper);border:1px solid var(--line);border-radius:8px;padding:7px 12px;font-size:12.5px;color:var(--ink-soft)}
.bk-viz .bk-kv b{font-family:var(--mono);color:var(--accent-deep);font-size:14px;margin-left:6px}
.bk-viz .bk-work{display:flex;flex-wrap:wrap;align-items:center;gap:10px;padding:10px 14px;background:var(--accent-soft);border-radius:8px;font-size:13px;color:var(--ink-soft);margin-bottom:12px}
.bk-viz .bk-work b{font-family:var(--mono);color:var(--accent-deep);font-size:15px}
.bk-viz .bk-work.flash{animation:bkflash .7s ease}
@keyframes bkflash{0%{background:#F6BD16;box-shadow:0 0 0 4px rgba(246,189,22,.25)}100%{background:var(--accent-soft)}}
.bk-viz .bk-table-wrap{overflow-x:auto}
.bk-viz table.bk-matrix{width:100%;border-collapse:collapse;font-size:12.5px;min-width:660px}
.bk-viz .bk-matrix th,.bk-viz .bk-matrix td{border:1px solid var(--line);padding:6px 8px;text-align:center}
.bk-viz .bk-matrix thead th{background:var(--bg);color:var(--ink-soft);font-weight:700}
.bk-viz .bk-matrix tbody td{font-family:var(--mono);color:var(--ink-soft);background:var(--paper);transition:background .25s,color .25s}
.bk-viz .bk-matrix td.bk-name{font-family:inherit;font-weight:700;color:var(--ink);background:var(--bg)}
.bk-viz tr.bk-check td{background:#EAF1FB;color:var(--accent-deep)}
.bk-viz tr.bk-granted td{background:#E6F5EC;color:#2F7A4B;font-weight:700}
.bk-viz td.bk-ok{background:#DCF1E5!important;color:#2F7A4B!important;font-weight:700}
.bk-viz td.bk-bad{background:#F9E4E3!important;color:#A83C38!important;font-weight:700}
.bk-viz td.bk-flash{background:#FFF3CE!important;color:#A96A17!important;font-weight:700}
.bk-viz .bk-seq{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:12px;font-size:12.5px;color:var(--ink-soft)}
.bk-viz .bk-chip{display:inline-flex;align-items:center;justify-content:center;min-width:34px;height:28px;padding:0 8px;border-radius:7px;background:#3E8E5A;color:#fff;font-weight:700;font-family:var(--mono);font-size:12px}
.bk-viz .bk-chip.pending{background:var(--bg);color:var(--ink-faint);border:1px dashed var(--line)}
.bk-viz .bk-arrow{color:var(--ink-faint)}
.bk-viz .bk-req{margin-top:12px;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:var(--bg);font-size:12.5px;color:var(--ink-soft);line-height:1.7}
.bk-viz .bk-req b{color:var(--accent-deep)}
.bk-viz .bk-cmp{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.bk-viz .bk-cmp span{font-family:var(--mono);font-size:12px;border-radius:6px;padding:5px 9px;border:1px solid var(--line);background:var(--paper);color:var(--ink-soft)}
.bk-viz .bk-cmp span.ok{background:#DCF1E5;border-color:#B9DEC7;color:#2F7A4B}
.bk-viz .bk-cmp span.bad{background:#F9E4E3;border-color:#EFC4C2;color:#A83C38}
.bk-viz .bk-result{margin-top:12px;padding:10px 14px;border-radius:8px;font-size:13px;font-weight:700;line-height:1.6}
.bk-viz .bk-result.safe{background:#E6F5EC;border:1px solid #B9DEC7;color:#2F7A4B}
.bk-viz .bk-result.unsafe{background:#FBE9E8;border:1px solid #EFC4C2;color:#A83C38}
.bk-viz .bk-result.idle{background:var(--bg);border:1px solid var(--line);color:var(--ink-faint);font-weight:400}
</style>
<div class="panel viz-panel bk-viz">
  <h2 class="sec">死锁 · 交互式动画演示</h2>
  <p class="viz-intro">银行家算法在真正分配资源之前先做一次<strong>试分配</strong>，再用<strong>安全性算法</strong>寻找安全序列：若存在某个执行顺序让每个进程都能拿到全部所需资源并顺利完成，则状态安全，请求可被批准；否则拒绝请求，避免系统滑向死锁。这里对同一组 5 个进程、3 类资源的经典数据，逐步演示三种情形下的检查、试分配与安全序列推导过程，每步高亮正在检查的进程和发生变化的数值。</p>

  <div class="viz-toolbar">
    <div class="algo-tabs" role="tablist">
      <button type="button" class="algo-tab on" data-sc="init">初始状态 · 安全序列</button>
      <button type="button" class="algo-tab" data-sc="p1">P1 请求 (1,0,0) · 批准</button>
      <button type="button" class="algo-tab" data-sc="p4">P4 请求 (3,3,0) · 拒绝</button>
    </div>
  </div>

  <div class="viz-inputs">
    <div class="viz-inputs-head"><span class="ic">⚙</span> 系统资源状态（5 个进程 × 3 类资源 A / B / C）</div>
    <div class="bk-kv">
      <div>总资源 <b>(10, 5, 7)</b></div>
      <div>当前 Available <b id="bkAvail">3 3 2</b></div>
      <div>Need = Max − Allocation <b>见下表</b></div>
    </div>
    <div class="viz-note">经典数据：Max 为最大需求，Allocation 为已分配，Need 为尚需资源。安全性算法中 Work 初值取 Available，每找到一个可完成的进程就把它的 Allocation 还给 Work，最多扫描 n 轮。</div>
  </div>

  <div class="viz-stage">
    <div class="stage-head">
      <span class="policy-name" id="bkPhase">安全性算法 · 准备</span>
      <span class="clock">推进轮次 <b id="bkRound">0</b></span>
    </div>
    <div style="padding:14px 16px">
      <div class="bk-work" id="bkWorkBox">工作向量 Work = <b id="bkWork">3 3 2</b></div>
      <div class="bk-table-wrap">
        <table class="bk-matrix">
          <thead>
            <tr><th rowspan="2">进程</th><th colspan="3">Max</th><th colspan="3">Allocation</th><th colspan="3">Need</th><th rowspan="2">Finish</th><th rowspan="2">本步判定</th></tr>
            <tr><th>A</th><th>B</th><th>C</th><th>A</th><th>B</th><th>C</th><th>A</th><th>B</th><th>C</th></tr>
          </thead>
          <tbody id="bkRows"></tbody>
        </table>
      </div>
      <div class="bk-seq">安全序列：<span id="bkSeq"></span></div>
      <div class="bk-req" id="bkReqInfo">当前无资源请求，直接对初始状态执行安全性算法。</div>
      <div class="bk-cmp" id="bkCompare"></div>
      <div class="bk-result idle" id="bkResult">点击播放或下一步，逐轮观察安全性算法的推进。</div>
    </div>
  </div>

  <div class="viz-controls">
    <span class="step-info">步骤 <b id="bkCur">1</b> / <b id="bkTotal">1</b></span>
    <button type="button" class="ctrl-btn" id="bkReset" title="重置">⟲</button>
    <button type="button" class="ctrl-btn" id="bkPrev" title="上一步">◀</button>
    <button type="button" class="ctrl-btn play" id="bkPlay" title="播放/暂停">▶</button>
    <button type="button" class="ctrl-btn" id="bkNext" title="下一步">▶|</button>
    <div class="speed-ctrl">
      <button type="button" class="speed-btn" data-speed="0.5">0.5×</button>
      <button type="button" class="speed-btn on" data-speed="1">1×</button>
      <button type="button" class="speed-btn" data-speed="2">2×</button>
    </div>
    <span class="time-info">矩阵 <b>5×3</b></span>
  </div>

  <div class="viz-stats">
    <div class="stats-title">本步状态说明</div>
    <div class="step-desc" id="bkDesc">点击播放或下一步开始演示。</div>
  </div>

  <div class="compare-area">
    <div class="stats-title">三种情形对比（同一组 Max / Allocation）</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>情形</th><th>试分配后 Available</th><th>安全性算法结果</th><th>处理</th></tr></thead>
        <tbody>
          <tr><td><strong>初始状态</strong></td><td><code>(3, 3, 2)</code></td><td>安全序列 &lt;P1, P3, P0, P2, P4&gt;</td><td>系统安全</td></tr>
          <tr><td><strong>P1 请求 (1, 0, 0)</strong></td><td><code>(2, 3, 2)</code></td><td>安全序列 &lt;P1, P3, P0, P2, P4&gt;</td><td>批准请求</td></tr>
          <tr><td><strong>P4 请求 (3, 3, 0)</strong></td><td><code>(0, 0, 2)</code>（撤销）</td><td>找不到任何可推进进程</td><td>拒绝请求</td></tr>
        </tbody>
      </table>
    </div>
    <div class="compare-note">
      <div class="cn ok"><b>安全状态</b>不等于没有进程将来会请求更多资源，而是存在一个保证所有进程都能完成的执行顺序。银行家算法每次只批准"分配后仍安全"的请求，因此能规避死锁。</div>
      <div class="cn"><b>注</b>意每轮扫描都从 P0 重新开始：P3 推进后 Work 变为 (7,4,3)，此时 P0 的 Need 恰好等于 Work，立刻可以加入安全序列，不必等到下一轮才考虑它。</div>
      <div class="cn">请求先要过两道检查：<code>Request ≤ Need</code>（不超最大需求）与 <code>Request ≤ Available</code>（当前有足够资源）。试分配后若不安全，必须撤销试分配，回到原状态。</div>
    </div>
  </div>
</div>
"""

BODIES["ch3-1"] = r"""
<style>
.pg-viz .pg-input-row{display:flex;flex-wrap:wrap;align-items:flex-end;gap:12px}
.pg-viz .pg-field{display:flex;flex-direction:column;gap:5px;font-size:12.5px;color:var(--ink-soft)}
.pg-viz .pg-field input{width:110px;font-family:var(--mono);font-size:13px;padding:7px 9px;border:1px solid var(--line);border-radius:7px;background:var(--paper);color:var(--ink)}
.pg-viz .pg-field input:focus{outline:2px solid var(--accent-soft);border-color:var(--accent)}
.pg-viz .pg-btn{font-family:inherit;font-size:12.5px;font-weight:600;padding:8px 14px;border:1px solid var(--accent);border-radius:7px;background:var(--accent);color:#fff;cursor:pointer}
.pg-viz .pg-btn.ghost{background:var(--paper);color:var(--accent-deep)}
.pg-viz .pg-flow{display:flex;flex-wrap:wrap;align-items:center;gap:5px;padding:12px 16px;background:var(--bg);border-bottom:1px solid var(--line)}
.pg-viz .pg-node{font-size:12px;color:var(--ink-faint);border:1px solid var(--line);background:var(--paper);border-radius:20px;padding:6px 11px;transition:.2s;white-space:nowrap}
.pg-viz .pg-node.done{background:#E6F5EC;border-color:#B9DEC7;color:#2F7A4B}
.pg-viz .pg-node.active{background:var(--accent);border-color:var(--accent);color:#fff;font-weight:700;box-shadow:0 2px 8px rgba(91,143,249,.35)}
.pg-viz .pg-fa{color:var(--ink-faint);font-size:13px}
.pg-viz .pg-addrbar{display:flex;flex-wrap:wrap;gap:10px;padding:12px 16px;border-bottom:1px solid var(--line)}
.pg-viz .pg-seg{border:1px solid var(--line);border-radius:8px;padding:7px 12px;background:var(--paper);min-width:120px;transition:.2s}
.pg-viz .pg-seg .pg-sl{font-size:11px;color:var(--ink-faint)}
.pg-viz .pg-seg .pg-sv{font-family:var(--mono);font-size:16px;font-weight:700;color:var(--ink)}
.pg-viz .pg-seg .pg-sb{font-family:var(--mono);font-size:10.5px;color:var(--ink-faint)}
.pg-viz .pg-seg.hot{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.pg-viz .pg-grid{display:grid;grid-template-columns:1fr 1fr 1.5fr;gap:0}
.pg-viz .pg-col{padding:14px 16px;border-right:1px solid var(--line)}
.pg-viz .pg-col:last-child{border-right:none}
.pg-viz .pg-mini{min-width:0}
.pg-viz .pg-mini table{width:100%;border-collapse:collapse;font-size:12px}
.pg-viz .pg-mini th,.pg-viz .pg-mini td{border:1px solid var(--line);padding:5px 6px;text-align:center;font-family:var(--mono);color:var(--ink-soft)}
.pg-viz .pg-mini th{background:var(--bg);color:var(--ink-faint);font-family:inherit}
.pg-viz .pg-mini tr.hot td{background:#EAF1FB;color:var(--accent-deep);font-weight:700}
.pg-viz .pg-mini tr.bad td{background:#F9E4E3;color:#A83C38}
.pg-viz .pg-tlb{display:flex;flex-direction:column;gap:7px}
.pg-viz .pg-tlb-item{display:flex;align-items:center;gap:8px;border:1px solid var(--line);border-radius:7px;padding:6px 9px;background:var(--paper);font-family:var(--mono);font-size:12px;color:var(--ink-soft)}
.pg-viz .pg-tlb-item.hit{border-color:#3E8E5A;background:#E6F5EC;color:#2F7A4B;font-weight:700}
.pg-viz .pg-tlb-item.fresh{border-color:var(--accent);background:#EAF1FB;color:var(--accent-deep);font-weight:700}
.pg-viz .pg-mut{font-size:12px;color:var(--ink-faint);line-height:1.7}
.pg-viz .pg-mem{display:grid;grid-template-columns:repeat(4,1fr);gap:7px}
.pg-viz .pg-frame{border:1px solid var(--line);border-radius:7px;background:var(--paper);padding:7px 5px;text-align:center;transition:.2s}
.pg-viz .pg-frame .pg-fid{font-size:10.5px;color:var(--ink-faint)}
.pg-viz .pg-frame .pg-fv{font-family:var(--mono);font-size:13px;font-weight:700;color:var(--ink-soft);margin:2px 0}
.pg-viz .pg-frame.target{border:2px solid var(--accent);background:#EAF1FB;box-shadow:0 2px 10px rgba(91,143,249,.25)}
.pg-viz .pg-frame.target .pg-fv{color:var(--accent-deep)}
.pg-viz .pg-frame.err{border:2px solid #C25450;background:#FBE9E8}
.pg-viz .pg-pa{padding:12px 16px;background:var(--accent-soft);border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:10px;align-items:center;font-size:13px;color:var(--ink-soft)}
.pg-viz .pg-pa b{font-family:var(--mono);font-size:17px;color:var(--accent-deep)}
.pg-viz .pg-pa span{font-family:var(--mono);font-size:12px;color:var(--ink-faint)}
.pg-viz .pg-pa.err{background:#FBE9E8;color:#A83C38}
.pg-viz .pg-pa.err b{color:#A83C38}
.pg-viz .pg-chk td:last-child{font-family:var(--mono)}
@media(max-width:820px){.pg-viz .pg-grid{grid-template-columns:1fr}.pg-viz .pg-col{border-right:none;border-bottom:1px solid var(--line)}}
</style>
<div class="panel viz-panel pg-viz">
  <h2 class="sec">内存管理基础 · 交互式动画演示</h2>
  <p class="viz-intro">把程序"看到的"逻辑地址变成内存"认识的"物理地址，是存储管理的核心。这里用页大小 1 KB 的简化模型，逐步演示<strong>分页</strong>地址转换：拆分地址 → 查快表 TLB →（未命中时）查页表 → 拼接物理地址 → 访问内存；并可切换到<strong>分段</strong>与<strong>段页式</strong>，观察地址结构、越界检查和转换路径的差异。输入不同页号/段号与偏移，就能对比 TLB 命中与未命中的访存开销。</p>

  <div class="viz-toolbar">
    <div class="algo-tabs" role="tablist">
      <button type="button" class="algo-tab on" data-mode="paging">分页 · 页号 + 页内偏移</button>
      <button type="button" class="algo-tab" data-mode="segment">分段 · 段号 + 段内偏移</button>
      <button type="button" class="algo-tab" data-mode="segpage">段页式 · 段号 + 页号 + 偏移</button>
    </div>
  </div>

  <div class="viz-inputs">
    <div class="viz-inputs-head"><span class="ic">⚙</span> 逻辑地址输入</div>
    <div class="pg-input-row" id="pgInputs"></div>
    <div class="viz-note" id="pgNote">页大小 = 1 KB = 1024 B，偏移占 10 位。页表：页 0→框 5，1→2，2→7，3→0，4→3，5→6，6→1，7→4。TLB 初始缓存页 1、3、5；输入其它页号可观察未命中后的查表与回填过程。</div>
  </div>

  <div class="viz-stage">
    <div class="stage-head">
      <span class="policy-name" id="pgModeName">分页地址转换</span>
      <span class="clock">逻辑地址 <b id="pgLogic">—</b></span>
    </div>
    <div class="pg-flow" id="pgFlow"></div>
    <div class="pg-addrbar" id="pgAddrFlow"></div>
    <div class="pg-grid">
      <div class="pg-col">
        <div class="col-title" id="pgTableName">页表 Page Table</div>
        <div class="pg-mini" id="pgTable"></div>
      </div>
      <div class="pg-col">
        <div class="col-title">快表 TLB</div>
        <div id="pgTlb"></div>
      </div>
      <div class="pg-col">
        <div class="col-title">内存 · 8 个页框，每框 1 KB</div>
        <div class="pg-mem" id="pgMem"></div>
      </div>
    </div>
    <div class="pg-pa" id="pgPaBox">物理地址 <b id="pgPhys">—</b> <span id="pgExpr"></span></div>
  </div>

  <div class="viz-controls">
    <span class="step-info">步骤 <b id="pgCur">1</b> / <b id="pgTotal">1</b></span>
    <button type="button" class="ctrl-btn" id="pgReset" title="重置">⟲</button>
    <button type="button" class="ctrl-btn" id="pgPrev" title="上一步">◀</button>
    <button type="button" class="ctrl-btn play" id="pgPlay" title="播放/暂停">▶</button>
    <button type="button" class="ctrl-btn" id="pgNext" title="下一步">▶|</button>
    <div class="speed-ctrl">
      <button type="button" class="speed-btn" data-speed="0.5">0.5×</button>
      <button type="button" class="speed-btn on" data-speed="1">1×</button>
      <button type="button" class="speed-btn" data-speed="2">2×</button>
    </div>
    <span class="time-info">页大小 <b>1 KB</b></span>
  </div>

  <div class="viz-stats">
    <div class="stats-title">本步状态说明</div>
    <div class="step-desc" id="pgDesc">点击播放或下一步开始演示。</div>
    <div class="table-wrap" style="margin-top:12px">
      <table class="viz-table pg-chk">
        <thead><tr><th>检查项</th><th>当前值 / 判定</th></tr></thead>
        <tbody id="pgCheckBody"></tbody>
      </table>
    </div>
  </div>

  <div class="compare-area">
    <div class="stats-title">三种地址结构对比</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>方式</th><th>逻辑地址结构</th><th>转换关键</th><th>主要访存</th></tr></thead>
        <tbody>
          <tr><td><strong>分页</strong></td><td><code>页号 p | 页内偏移 d</code></td><td>页表按页号索引得页框号 b，PA = b×1KB + d；页框由系统分配，用户不可见</td><td>TLB 命中 1 次；未命中 2 次</td></tr>
          <tr><td><strong>分段</strong></td><td><code>段号 s | 段内偏移 d</code></td><td>段表给出该段基址与段长，先查 d 是否小于段长，再算 PA = 基址 + d；段是用户可见的逻辑单位</td><td>段表命中 1 次 + 越界检查</td></tr>
          <tr><td><strong>段页式</strong></td><td><code>段号 s | 段内页号 p | 页内偏移 d</code></td><td>先查段表得到该段的页表，再按段内页号查页表得页框号，最后拼接 PA = b×1KB + d</td><td>段表 + 页表 + 内存，共 3 次</td></tr>
        </tbody>
      </table>
    </div>
    <div class="compare-note">
      <div class="cn ok"><b>TLB 的作用</b>：把最近用过的"页号 → 页框号"映射存在高速缓存中。命中时不必访问内存里的页表，因此分页地址转换的实际访存次数从 2 次降为 1 次。</div>
      <div class="cn"><b>越界检查</b>：分页由页号是否超过页表长度即可判定；分段必须检查段内偏移是否小于段长，段长不固定，越界会触发地址越界中断。</div>
      <div class="cn"><b>碎片差异</b>：分页以固定大小页框分配，只有页内碎片；分段按段长分配，会产生段间碎片；段页式兼有分段的逻辑清晰与分页的离散分配优点。</div>
    </div>
  </div>
</div>
"""

BODIES["ch3-2"] = r"""
<style>
.pm-viz .pm-input-row{display:flex;flex-wrap:wrap;align-items:flex-end;gap:12px}
.pm-viz .pm-field{display:flex;flex-direction:column;gap:5px;font-size:12.5px;color:var(--ink-soft)}
.pm-viz .pm-field input{padding:7px 9px;border:1px solid var(--line);border-radius:7px;background:var(--paper);color:var(--ink);font-family:var(--mono);font-size:13px}
.pm-viz .pm-field small{font-size:11px;color:var(--ink-faint)}
.pm-viz .pm-btn{font-family:inherit;font-size:12.5px;font-weight:600;padding:8px 14px;border:1px solid var(--accent);border-radius:7px;background:var(--accent);color:#fff;cursor:pointer}
.pm-viz .pm-btn.ghost{background:var(--paper);color:var(--accent-deep)}
.pm-viz .pm-strip{display:flex;flex-wrap:wrap;gap:5px;padding:12px 16px;border-bottom:1px solid var(--line);background:var(--bg)}
.pm-viz .pm-pill{min-width:28px;height:28px;padding:0 6px;border-radius:6px;border:1px solid var(--line);background:var(--paper);color:var(--ink-faint);font-family:var(--mono);font-size:12px;display:inline-flex;align-items:center;justify-content:center}
.pm-viz .pm-pill.hit{background:#E6F5EC;border-color:#B9DEC7;color:#2F7A4B}
.pm-viz .pm-pill.fault{background:#FBE9E8;border-color:#EFC4C2;color:#A83C38}
.pm-viz .pm-pill.cur{border:2px solid var(--accent);color:var(--accent-deep);font-weight:700;box-shadow:0 0 0 3px var(--accent-soft)}
.pm-viz .pm-grid{display:grid;grid-template-columns:1fr 1fr;gap:0}
.pm-viz .pm-col{padding:14px 16px;border-right:1px solid var(--line)}
.pm-viz .pm-col:last-child{border-right:none}
.pm-viz .pm-frames{display:flex;gap:9px;flex-wrap:wrap}
.pm-viz .pm-frame{width:74px;border:1px solid var(--line);border-radius:9px;background:var(--paper);padding:9px 5px;text-align:center;transition:.2s}
.pm-viz .pm-frame .pm-fid{font-size:10.5px;color:var(--ink-faint)}
.pm-viz .pm-frame .pm-fp{font-family:var(--mono);font-size:19px;font-weight:800;color:var(--ink);margin:3px 0}
.pm-viz .pm-frame .pm-fi{font-size:10.5px;color:var(--ink-faint);font-family:var(--mono)}
.pm-viz .pm-frame.target{border:2px solid var(--accent);background:#EAF1FB}
.pm-viz .pm-frame.hit{border:2px solid #3E8E5A;background:#E6F5EC}
.pm-viz .pm-frame.victim{border:2px solid #C25450;background:#FBE9E8;animation:pmshake .35s}
.pm-viz .pm-frame.new{border:2px solid var(--accent);background:#EAF1FB;box-shadow:0 0 0 3px var(--accent-soft)}
@keyframes pmshake{0%{transform:translateX(0)}25%{transform:translateX(-3px)}75%{transform:translateX(3px)}100%{transform:translateX(0)}}
.pm-viz .pm-aux{display:flex;flex-wrap:wrap;gap:7px;align-items:center;min-height:70px}
.pm-viz .pm-tag{font-size:11px;color:var(--ink-faint);margin-right:2px}
.pm-viz .pm-cell{border:1px solid var(--line);border-radius:7px;background:var(--paper);padding:6px 9px;font-family:var(--mono);font-size:12px;color:var(--ink-soft)}
.pm-viz .pm-cell.victim{border-color:#C25450;background:#FBE9E8;color:#A83C38;font-weight:700}
.pm-viz .pm-cell.cur{border-color:var(--accent);background:#EAF1FB;color:var(--accent-deep);font-weight:700}
.pm-viz .pm-cell.use1{background:#FFF3CE;border-color:#E8CF7A;color:#A96A17}
.pm-viz .pm-hand{font-size:11px;color:var(--accent-deep);font-weight:700}
.pm-viz .pm-verdict{padding:11px 16px;font-size:13px;font-weight:700;border-top:1px solid var(--line);background:var(--bg);color:var(--ink-soft)}
.pm-viz .pm-verdict.hit{background:#E6F5EC;color:#2F7A4B}
.pm-viz .pm-verdict.fault{background:#FBE9E8;color:#A83C38}
.pm-viz .pm-verdict.victim{background:#FFF3CE;color:#A96A17}
.pm-viz .pm-verdict.load{background:#EAF1FB;color:var(--accent-deep)}
.pm-viz .pm-metrics{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:12px}
.pm-viz .pm-metrics>div{background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:7px 12px;font-size:12px;color:var(--ink-soft)}
.pm-viz .pm-metrics b{font-family:var(--mono);font-size:15px;color:var(--accent-deep);margin-left:5px}
.pm-viz .pm-metrics .fault b{color:#A83C38}
.pm-viz .pm-log-wrap{max-height:230px;overflow:auto;border:1px solid var(--line);border-radius:8px}
.pm-viz .pm-log-wrap table{width:100%;border-collapse:collapse;font-size:12px}
.pm-viz .pm-log-wrap th,.pm-viz .pm-log-wrap td{border-bottom:1px solid var(--line);padding:5px 10px;text-align:center;color:var(--ink-soft)}
.pm-viz .pm-log-wrap th{background:var(--bg);position:sticky;top:0;color:var(--ink-faint)}
.pm-viz .pm-log-wrap td.f{color:#A83C38;font-weight:700}
.pm-viz .pm-log-wrap td.h{color:#2F7A4B;font-weight:700}
.pm-viz .pm-best{background:#E6F5EC!important}
@media(max-width:820px){.pm-viz .pm-grid{grid-template-columns:1fr}.pm-viz .pm-col{border-right:none;border-bottom:1px solid var(--line)}}
</style>
<div class="panel viz-panel pm-viz">
  <h2 class="sec">虚拟内存管理 · 交互式动画演示</h2>
  <p class="viz-intro">内存块装满后又要调入新页，该淘汰谁？<strong>页面置换算法</strong>决定牺牲页：FIFO 淘汰最早装入的页，LRU 淘汰最久未用的页，CLOCK 用使用位做近似，OPT 淘汰将来最晚才用的页（理论最优，需预知访问串）。这里给定访问序列和内存块数，逐步演示每次访问的命中判定、牺牲页选择、装入与统计，并实时对比四种算法的缺页率。</p>

  <div class="viz-toolbar">
    <div class="algo-tabs" role="tablist">
      <button type="button" class="algo-tab on" data-algo="fifo">FIFO 先进先出</button>
      <button type="button" class="algo-tab" data-algo="lru">LRU 最近最久未用</button>
      <button type="button" class="algo-tab" data-algo="clock">CLOCK 时钟置换</button>
      <button type="button" class="algo-tab" data-algo="opt">OPT 最佳置换</button>
    </div>
  </div>

  <div class="viz-inputs">
    <div class="viz-inputs-head"><span class="ic">⚙</span> 实验参数</div>
    <div class="pm-input-row">
      <label class="pm-field">内存块数 <input type="number" id="pmFrames" min="2" max="5" value="3"><small>2 ~ 5</small></label>
      <label class="pm-field" style="flex:1;min-width:260px">页面访问序列 <input type="text" id="pmSeq" style="width:100%" value="7 0 1 2 0 3 0 4 2 3 0 3 2 1 2 0 1 7 0 1"><small>用空格分隔的页号</small></label>
      <button type="button" class="pm-btn" id="pmApply">应用参数</button>
      <button type="button" class="pm-btn ghost" id="pmPreset">恢复经典序列</button>
    </div>
    <div class="viz-note">经典序列：7 0 1 2 0 3 0 4 2 3 0 3 2 1 2 0 1 7 0 1，3 个内存块。修改参数后点击下方"应用参数"重新模拟；切换算法会从头重播。</div>
  </div>

  <div class="viz-stage">
    <div class="stage-head">
      <span class="policy-name" id="pmAlgoName">FIFO · 先进先出</span>
      <span class="clock">访问进度 <b id="pmPos">0</b> / <b id="pmLen">20</b></span>
    </div>
    <div class="pm-strip" id="pmStrip"></div>
    <div class="pm-grid">
      <div class="pm-col">
        <div class="col-title">内存块（页框）</div>
        <div class="pm-frames" id="pmFramesBox"></div>
      </div>
      <div class="pm-col">
        <div class="col-title">算法辅助结构</div>
        <div class="pm-aux" id="pmAux"></div>
      </div>
    </div>
    <div class="pm-verdict" id="pmVerdict">点击播放或下一步，观察每次访问如何处理。</div>
  </div>

  <div class="viz-controls">
    <span class="step-info">步骤 <b id="pmCur">1</b> / <b id="pmTotal">1</b></span>
    <button type="button" class="ctrl-btn" id="pmReset" title="重置">⟲</button>
    <button type="button" class="ctrl-btn" id="pmPrev" title="上一步">◀</button>
    <button type="button" class="ctrl-btn play" id="pmPlay" title="播放/暂停">▶</button>
    <button type="button" class="ctrl-btn" id="pmNext" title="下一步">▶|</button>
    <div class="speed-ctrl">
      <button type="button" class="speed-btn" data-speed="0.5">0.5×</button>
      <button type="button" class="speed-btn on" data-speed="1">1×</button>
      <button type="button" class="speed-btn" data-speed="2">2×</button>
    </div>
    <span class="time-info">缺页率 <b id="pmRateTop">0%</b></span>
  </div>

  <div class="viz-stats">
    <div class="stats-title">本步状态说明</div>
    <div class="step-desc" id="pmDesc">点击播放或下一步开始演示。</div>
    <div class="pm-metrics">
      <div>已访问 <b id="pmVisited">0</b></div>
      <div>命中 <b id="pmHit">0</b></div>
      <div class="fault">缺页 <b id="pmFault">0</b></div>
      <div>缺页率 <b id="pmRate">0.00%</b></div>
    </div>
    <div class="table-wrap" style="margin-top:4px">
      <div class="pm-log-wrap">
        <table class="viz-table">
          <thead><tr><th>访问次序</th><th>页面</th><th>结果</th><th>牺牲页</th><th>装入后内存块</th></tr></thead>
          <tbody id="pmLogBody"></tbody>
        </table>
      </div>
    </div>
  </div>

  <div class="compare-area">
    <div class="stats-title">四种算法对比（当前访问序列与内存块数，随参数实时更新）</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>算法</th><th>命中次数</th><th>缺页次数</th><th>缺页率</th><th>评价</th></tr></thead>
        <tbody id="pmCompareBody"></tbody>
      </table>
    </div>
    <div class="compare-note">
      <div class="cn ok"><b>OPT</b> 是理论下界：它淘汰将来最晚才被访问（或永不访问）的页，但必须预知整个访问串，无法真正实现，常作为衡量其它算法优劣的标准。</div>
      <div class="cn"><b>LRU</b> 利用局部性原理，用过去最近的使用情况预测未来，性能通常接近 OPT；实现需要额外的栈或硬件支持，本页用"最近使用顺序"链表展示。</div>
      <div class="cn"><b>CLOCK</b> 是 LRU 的低成本近似：使用位为 1 的页给第二次机会（清 0 后指针前移），遇到使用位为 0 的页即淘汰，只需较少的硬件开销。</div>
      <div class="cn"><b>FIFO</b> 实现最简单，但可能淘汰经常访问的页，甚至出现"给更多内存块反而缺页更多"的 Belady 异常，本页切换块数即可观察。</div>
    </div>
  </div>
</div>
"""
