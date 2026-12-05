# -*- coding: utf-8 -*-
"""文件管理可视化演示正文（ch4-1 / ch4-2 / ch4-3）。"""
BODIES = {}

BODIES["ch4-1"] = r"""
<div class="panel viz-panel">
<style>
.f1-body{display:grid;grid-template-columns:1.7fr 1fr;gap:16px}
.f1-grid{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}
.f1-blk{min-height:60px;border:1px solid var(--line);border-radius:8px;background:var(--bg);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;transition:.18s;text-align:center;padding:4px}
.f1-bno{font-family:var(--mono);font-size:11px;color:var(--ink-faint)}
.f1-btxt{font-size:11px;font-weight:600;color:var(--ink-soft);line-height:1.25}
.f1-blk.t1{background:#E8F1F9;border-color:#A9C9E8}
.f1-blk.t1 .f1-btxt{color:var(--accent-deep)}
.f1-blk.t2{background:#F1ECF8;border-color:#CDBBE6}
.f1-blk.t2 .f1-btxt{color:#6A4BA0}
.f1-blk.t3{background:#FFF6DF;border-color:#EBD391}
.f1-blk.t3 .f1-btxt{color:#926500}
.f1-blk.hi{border-width:2px;border-color:#C25450;background:#FDECEA;box-shadow:0 0 0 3px rgba(194,84,80,.16);transform:translateY(-2px)}
.f1-blk.hi .f1-btxt{color:#A5322E}
.f1-side{display:flex;flex-direction:column;gap:12px}
.f1-card{border:1px solid var(--line);border-radius:9px;background:var(--paper);padding:12px}
.f1-kv{display:flex;justify-content:space-between;gap:10px;font-size:12.5px;padding:6px 0;border-bottom:1px dashed var(--line)}
.f1-kv:last-child{border-bottom:none}
.f1-kv span{color:var(--ink-faint)}
.f1-kv b{color:var(--accent-deep);font-family:var(--mono)}
.f1-idx-title{font-size:11.5px;color:var(--ink-faint);margin-bottom:8px}
.f1-idx-row{display:flex;flex-wrap:wrap;gap:6px}
.f1-idx-cell{border:1px solid #EBD391;background:#FFF9E8;border-radius:7px;padding:5px 8px;font-size:11px;color:#926500;font-family:var(--mono)}
.f1-idx-cell b{font-size:12.5px;margin-left:4px;color:#7A5400}
.f1-idx-none{font-size:12px;color:var(--ink-faint);font-style:italic}
.f1-access{border-top:1px solid var(--line);background:var(--paper);padding:12px 16px}
.f1-ac-head{font-size:12.5px;color:var(--ink-soft);margin-bottom:8px}
.f1-ac-head b{color:var(--accent-deep)}
.f1-path{display:flex;align-items:center;flex-wrap:wrap;gap:4px;margin-bottom:6px}
.f1-hop{border:1px solid var(--line);border-radius:7px;padding:5px 10px;font-size:12px;font-family:var(--mono);color:var(--ink-soft);background:var(--bg)}
.f1-hop.hit{background:#5AD8A6;border-color:#3E8E5A;color:#fff;font-weight:700}
.f1-arrow{color:var(--ink-faint);font-size:13px}
.f1-how{font-size:12px;color:var(--ink-faint);line-height:1.6}
.f1-muted{font-size:12px;color:var(--ink-faint);font-style:italic}
.f1-params{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:8px}
@media (max-width:820px){.f1-body{grid-template-columns:1fr}.f1-grid{grid-template-columns:repeat(4,minmax(0,1fr))}}
</style>
  <h2 class="sec">文件系统基础 · 文件物理结构 · 交互式动画演示</h2>
  <p class="viz-intro">文件的数据最终要落到磁盘块上。“物理结构”决定逻辑块如何映射到物理块。这里演示<strong>连续分配、链接分配、索引分配</strong>三种方式：先看一个 5 块的文件怎样被放入磁盘，再按随机顺序读取第 3、0、4 块，观察每一步高亮的物理块和定位路径，直接比较随机访问效率与扩展开销。</p>

  <div class="viz-toolbar">
    <div class="algo-tabs" role="tablist">
      <button type="button" class="algo-tab on" data-algo="contig">连续分配</button>
      <button type="button" class="algo-tab" data-algo="linked">链接分配</button>
      <button type="button" class="algo-tab" data-algo="indexed">索引分配</button>
    </div>
  </div>

  <div class="viz-inputs">
    <div class="viz-inputs-head"><span class="ic">⚙</span> 演示参数（固定示例）</div>
    <div class="f1-params">
      <div class="pi-row">文件 <b>test.dat</b> · <b>5</b> 个逻辑块 · 磁盘 <b>12</b> 个物理块（0~11）</div>
      <div class="pi-row">随机访问序列：逻辑块 <b>3 → 0 → 4</b>，观察三种方式的定位过程</div>
    </div>
    <div class="viz-note">块内文字表示存放的内容；<strong>红色高亮</strong>表示本步正在访问的物理块。连续分配用“起始块 + i”直接计算，链接分配沿指针链逐块后移，索引分配先查索引块再取数据块。</div>
  </div>

  <div class="viz-stage">
    <div class="stage-head">
      <span class="policy-name" id="allocName">连续分配 Contiguous</span>
      <span class="clock">阶段 <b id="fsPhase">准备</b> · 磁盘I/O <b id="ioCount">0</b></span>
    </div>
    <div class="f1-body">
      <div>
        <div style="padding:12px 16px 6px"><div class="col-title">磁盘块 Disk Blocks（每块 1KB）</div></div>
        <div id="diskGrid" class="f1-grid" style="padding:0 16px 14px"></div>
      </div>
      <div class="f1-side" style="padding:12px 16px">
        <div class="f1-card">
          <div class="col-title">文件控制块 FCB / 目录项</div>
          <div id="fcbBox"></div>
        </div>
        <div class="f1-card">
          <div class="col-title">索引块 Index Block</div>
          <div id="idxBox"></div>
        </div>
      </div>
    </div>
    <div class="f1-access" id="fsAccess"></div>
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
  </div>

  <div class="viz-stats">
    <div class="stats-title">本步状态说明</div>
    <div class="step-desc" id="stepDesc">点击播放或下一步开始演示。</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>项目</th><th>当前值</th><th>说明</th></tr></thead>
        <tbody id="statBody"></tbody>
      </table>
    </div>
  </div>

  <div class="compare-area">
    <div class="stats-title">三种物理结构对比</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>对比项</th><th>连续分配</th><th>链接分配</th><th>索引分配</th></tr></thead>
        <tbody>
          <tr><td>随机访问第 i 块</td><td>1 次 I/O，直接算出地址</td><td>i+1 次 I/O，必须沿链走</td><td>2 次 I/O，先查索引再取数</td></tr>
          <tr><td>存放位置</td><td>必须连续的一整片</td><td>任意空闲块均可</td><td>任意空闲块均可</td></tr>
          <tr><td>额外空间开销</td><td>无</td><td>每块一个指针</td><td>需要专门的索引块</td></tr>
          <tr><td>文件扩展</td><td>困难，需连续空间，易产生外部碎片</td><td>容易，找到空闲块即可接入链尾</td><td>容易，索引项溢出时可再加索引块</td></tr>
          <tr><td>支持直接存取</td><td>支持</td><td>不支持</td><td>支持</td></tr>
        </tbody>
      </table>
    </div>
    <div class="compare-note">
      <div class="cn ok"><b>连续分配</b>访问最快，但要求整块连续空间，文件增长时往往需要整体搬迁，且会产生外部碎片。</div>
      <div class="cn"><b>链接分配</b>空间利用率高、扩展方便，但只能顺序访问，随机读第 i 块要读 i+1 次磁盘，且指针占去少量块空间。</div>
      <div class="cn"><b>索引分配</b>兼顾离散存放与直接访问，代价是多一次读索引块的 I/O 以及索引块本身的空间开销。</div>
    </div>
  </div>
</div>
"""

BODIES["ch4-2"] = r"""
<div class="panel viz-panel">
<style>
.f2-body{display:grid;grid-template-columns:1.05fr 1fr 1fr;gap:12px}
.f2-card{border:1px solid var(--line);border-radius:9px;background:var(--paper);padding:12px;min-width:0}
.f2-subtitle{font-size:11.5px;font-weight:700;color:var(--ink-faint);margin-bottom:9px;letter-spacing:.03em}
.f2-node{display:flex;align-items:center;gap:8px;padding-top:5px;padding-bottom:5px;border-radius:6px;font-size:12.5px;transition:.18s;white-space:nowrap;overflow:hidden}
.f2-badge{width:20px;height:20px;border-radius:5px;color:#fff;font-size:10.5px;font-weight:700;display:inline-flex;align-items:center;justify-content:center;flex:0 0 20px;background:#9270CA}
.f2-badge.dir{background:#5B8FF9}.f2-badge.file{background:#5AD8A6}.f2-badge.link{background:#F6BD16;color:#5C4200}
.f2-nm{color:var(--ink);overflow:hidden;text-overflow:ellipsis}
.f2-ino{margin-left:auto;font-family:var(--mono);font-size:10.5px;color:var(--ink-faint);flex:0 0 auto}
.f2-node.cwd{background:var(--accent-soft)}
.f2-node.visited{background:#F0F5FA}.f2-node.visited .f2-nm{color:var(--accent-deep)}
.f2-node.active{background:#FFF4D6;box-shadow:inset 0 0 0 1px #EBD391}
.f2-node.found{background:#E9F6EE;box-shadow:inset 0 0 0 1px #A9DBBE}
.f2-node.new{background:#ECF7F0;box-shadow:inset 0 0 0 1px #B9E0C6}
.f2-node.err{background:#FDECEA;box-shadow:inset 0 0 0 1px #EBA9A5}
.f2-node.del .f2-nm{text-decoration:line-through;color:var(--ink-faint);opacity:.65}
.f2-inodes{display:flex;flex-direction:column;gap:7px;max-height:310px;overflow:auto}
.f2-inode{border:1px solid var(--line);border-radius:8px;padding:8px 10px;background:var(--paper);transition:.18s}
.f2-inode.hi{border-color:#C25450;box-shadow:0 0 0 2px rgba(194,84,80,.14);background:#FDECEA}
.f2-inode.dead{opacity:.45;background:#F6F7F9}
.f2-inode.dead .f2-in-top b{text-decoration:line-through}
.f2-in-top{display:flex;justify-content:space-between;font-size:11.5px;color:var(--accent-deep)}
.f2-in-top span{color:var(--ink-faint)}
.f2-in-label{font-size:12px;color:var(--ink);margin:3px 0;font-family:var(--mono)}
.f2-in-meta{font-size:10.5px;color:var(--ink-faint)}
.f2-in-meta b{color:#A96A17}
.f2-ent-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch}
.f2-ent{width:100%;min-width:0;table-layout:fixed;border-collapse:collapse;font-size:12px}
.f2-ent th,.f2-ent td{text-align:left;padding:5px 7px;border-bottom:1px solid var(--line)}
.f2-ent th{color:var(--ink-faint);font-weight:600;font-size:11px}
.f2-ent tr.match{background:#E9F6EE}.f2-ent tr.match td{color:#2D7245;font-weight:700}
.f2-ent tr.del td{text-decoration:line-through;opacity:.5}
.f2-bottom{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}
.f2-prog{display:flex;align-items:center;flex-wrap:wrap;gap:5px}
.f2-seg{border:1px solid var(--line);background:var(--bg);border-radius:6px;padding:5px 9px;font-size:12px;font-family:var(--mono);color:var(--ink-faint)}
.f2-seg.active{background:#FFF4D6;border-color:#EBD391;color:#8A6100;font-weight:700}
.f2-seg.done{background:#E9F6EE;border-color:#A9DBBE;color:#2D7245;font-weight:700}
.f2-arrow{color:var(--ink-faint)}
.f2-chain{font-size:12px;font-family:var(--mono);color:var(--accent-deep);line-height:1.7;word-break:break-all}
.f2-link{font-size:12.5px;border-radius:7px;padding:9px 11px;line-height:1.5}
.f2-link.ok{background:#ECF7F0;border:1px solid #A9DBBE;color:#2D7245}
.f2-link.bad{background:#FDECEA;border:1px solid #EBA9A5;color:#A5322E}
.f2-link.gone{background:var(--bg);border:1px solid var(--line);color:var(--ink-faint)}
.f2-muted{font-size:12px;color:var(--ink-faint);font-style:italic}
@media (max-width:900px){.f2-body,.f2-bottom{grid-template-columns:1fr}}
</style>
  <h2 class="sec">目录 · 文件目录检索与链接 · 交互式动画演示</h2>
  <p class="viz-intro">目录的本质是“文件名到 inode 号”的映射表。这里先用一棵树形目录，逐步演示<strong>绝对路径 / 相对路径</strong>怎样逐层匹配目录项；再切换<strong>硬链接与软链接</strong>，观察创建链接、删除原文件、再次访问链接时，引用计数和悬空指针的不同表现。</p>

  <div class="viz-toolbar">
    <div class="algo-tabs" role="tablist">
      <button type="button" class="algo-tab on" data-algo="abs">绝对路径检索</button>
      <button type="button" class="algo-tab" data-algo="rel">相对路径检索</button>
      <button type="button" class="algo-tab" data-algo="hard">硬链接</button>
      <button type="button" class="algo-tab" data-algo="soft">软链接</button>
    </div>
  </div>

  <div class="viz-inputs">
    <div class="viz-inputs-head"><span class="ic">⚙</span> 演示设置（固定示例）</div>
    <div class="f1-params">
      <div class="pi-row">绝对路径：<b>/home/user/file.txt</b> · 相对路径：从 <b>/home/user</b> 出发的 <b>../user/file.txt</b></div>
      <div class="pi-row">目标文件 file.txt 位于 inode <b>9</b> · 软链接分配新 inode <b>10</b></div>
    </div>
    <div class="viz-note">左侧为目录树，中间为 inode 节点信息，右侧为当前目录的目录项表。<strong>黄色</strong>表示正在解析的目录项，<strong>红色</strong>表示被删除或出错的对象。</div>
  </div>

  <div class="viz-stage">
    <div class="stage-head">
      <span class="policy-name" id="demoName">绝对路径检索 Absolute Path</span>
      <span class="clock">当前目录 <b id="curDirLabel">/</b> · 引用计数 <b id="refCount">—</b></span>
    </div>
    <div class="f2-body" style="padding:12px">
      <div class="f2-card"><div class="col-title">目录树 Directory Tree</div><div id="treeBox"></div></div>
      <div class="f2-card"><div class="col-title">inode 节点</div><div class="f2-inodes" id="inodeBox"></div></div>
      <div class="f2-card"><div class="col-title">目录项表</div><div id="entryBox"></div></div>
    </div>
    <div class="f2-bottom" style="padding:0 12px 14px">
      <div class="f2-card"><div id="pathBox"></div></div>
      <div class="f2-card"><div id="linkBox"></div></div>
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
  </div>

  <div class="viz-stats">
    <div class="stats-title">本步状态说明</div>
    <div class="step-desc" id="stepDesc">点击播放或下一步开始演示。</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>项目</th><th>当前值</th><th>说明</th></tr></thead>
        <tbody id="statBody"></tbody>
      </table>
    </div>
  </div>

  <div class="compare-area">
    <div class="stats-title">硬链接与软链接对比</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>对比项</th><th>硬链接</th><th>软链接（符号链接）</th></tr></thead>
        <tbody>
          <tr><td>目录项指向</td><td>直接指向同一个 inode</td><td>保存目标文件的路径字符串</td></tr>
          <tr><td>是否新建 inode</td><td>否，只是多一条目录项</td><td>是，新建 inode 存放路径</td></tr>
          <tr><td>目标引用计数</td><td>创建时 +1，删除链接时 -1</td><td>不改变</td></tr>
          <tr><td>删除原文件后</td><td>链接仍可正常访问文件内容</td><td>链接悬空，访问失败</td></tr>
          <tr><td>删除链接的影响</td><td>计数减 1，归零才回收文件</td><td>只回收链接自身，不影响目标</td></tr>
          <tr><td>跨文件系统</td><td>通常不允许</td><td>允许</td></tr>
        </tbody>
      </table>
    </div>
    <div class="compare-note">
      <div class="cn ok"><b>硬链接</b>本质上是“同一个文件的多个名字”。只有引用计数降为 0 时，inode 和数据块才真正被回收。</div>
      <div class="cn"><b>软链接</b>是一个独立的小文件，内容是路径。它通过二次解析找到目标，因此目标改名或删除后会出现悬空链接。</div>
      <div class="cn"><b>路径解析</b>从根目录（绝对路径）或当前工作目录（相对路径）出发，逐级读取目录项中的“名字 → inode 号”，直到最后一级。</div>
    </div>
  </div>
</div>
"""

BODIES["ch4-3"] = r"""
<div class="panel viz-panel">
<style>
.f3-disk{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:7px}
.f3-blk{min-height:46px;border:1px solid var(--line);border-radius:7px;background:var(--bg);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;transition:.18s;text-align:center}
.f3-bno{font-family:var(--mono);font-size:10.5px;color:var(--ink-faint)}
.f3-btxt{font-size:10.5px;color:var(--ink-soft)}
.f3-blk.free{background:#ECF5EE;border-color:#BEDFC9}.f3-blk.free .f3-btxt{color:#2D7245}
.f3-blk.used{background:var(--bg)}.f3-blk.used .f3-btxt{color:var(--ink-faint)}
.f3-blk.link{background:#F1ECF8;border-color:#CDBBE6}.f3-blk.link .f3-btxt{color:#6A4BA0}
.f3-blk.top{background:#FFF4D6;border-color:#EBD391}.f3-blk.top .f3-btxt{color:#8A6100;font-weight:700}
.f3-blk.hi{border:2px solid #C25450;box-shadow:0 0 0 3px rgba(194,84,80,.14);transform:translateY(-2px)}
.f3-dsbox{margin-top:14px;border-top:1px solid var(--line);padding:12px 16px 16px;background:var(--paper)}
.f3-subtitle{font-size:12px;font-weight:700;color:var(--ink-faint);margin-bottom:9px}
.f3-tab{width:100%;border-collapse:collapse;font-size:12.5px}
.f3-tab th,.f3-tab td{text-align:left;padding:6px 10px;border-bottom:1px solid var(--line)}
.f3-tab th{color:var(--ink-faint);font-size:11.5px}
.f3-tab tr.scan{background:#FFF4D6}.f3-tab tr.act{background:#E9F6EE;font-weight:700;color:#2D7245}
.f3-empty{color:var(--ink-faint);font-style:italic;text-align:center!important}
.f3-chain{display:flex;align-items:center;flex-wrap:wrap;gap:5px}
.f3-head{font-size:11.5px;font-weight:700;color:var(--accent-deep);background:var(--accent-soft);border-radius:6px;padding:5px 8px}
.f3-cnode{border:1px solid #BEDFC9;background:#ECF5EE;color:#2D7245;border-radius:6px;padding:5px 9px;font-family:var(--mono);font-size:12px}
.f3-cnode.act{background:#5AD8A6;border-color:#3E8E5A;color:#fff;font-weight:700}
.f3-carrow{color:var(--ink-faint)}
.f3-nil{font-size:12px;color:var(--ink-faint);font-style:italic}
.f3-bits{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:7px}
.f3-bit{border:1px solid var(--line);border-radius:7px;display:flex;flex-direction:column;align-items:center;padding:6px 0;background:var(--bg)}
.f3-bit .f3-bi{font-family:var(--mono);font-size:10px;color:var(--ink-faint)}
.f3-bit b{font-family:var(--mono);font-size:17px;line-height:1.3}
.f3-bit.zero b{color:#2D7245}.f3-bit.one b{color:#A5322E}
.f3-bit.scan{border-color:#F6BD16;background:#FFF9E8;box-shadow:0 0 0 2px rgba(246,189,22,.22)}
.f3-bit.flip{border-color:#C25450;background:#FDECEA;box-shadow:0 0 0 2px rgba(194,84,80,.18)}
.f3-sb{display:flex;gap:7px;flex-wrap:wrap}
.f3-slot{border:1px solid #BEDFC9;background:#ECF5EE;color:#2D7245;border-radius:7px;padding:7px 12px;font-family:var(--mono);font-size:13px}
.f3-slot.top{background:#FFF4D6;border-color:#EBD391;color:#8A6100;font-weight:700;box-shadow:0 0 0 2px rgba(246,189,22,.2)}
.f3-slot.link{background:#F1ECF8;border-color:#CDBBE6;color:#6A4BA0;font-weight:700}
.f3-grps{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:9px}
.f3-grp{border:1px solid var(--line);border-radius:8px;padding:9px 11px;background:var(--bg)}
.f3-grp.active{border-color:#5B8FF9;background:#E8F1F9;box-shadow:0 0 0 2px rgba(91,143,249,.15)}
.f3-grp.used{opacity:.45}
.f3-gh{font-size:11.5px;color:var(--accent-deep);font-weight:700;margin-bottom:7px}
.f3-gl{display:flex;flex-wrap:wrap;gap:5px}
.f3-gn{font-family:var(--mono);font-size:11.5px;color:var(--ink-soft);border:1px solid var(--line);background:var(--paper);border-radius:5px;padding:3px 6px}
.f3-note{font-size:12px;color:var(--ink-soft);background:var(--accent-soft);border-left:3px solid var(--accent);border-radius:6px;padding:8px 11px;margin-top:12px;line-height:1.6}
@media (max-width:760px){.f3-disk,.f3-bits{grid-template-columns:repeat(4,minmax(0,1fr))}}
</style>
  <h2 class="sec">文件系统实现 · 空闲空间管理 · 交互式动画演示</h2>
  <p class="viz-intro">文件系统的“空闲空间管理”负责记录哪些磁盘块可用，并在分配、回收时更新数据结构。这里切换<strong>空闲表法、空闲链表法、位示图法、成组链接法</strong>，逐步观察分配块与回收块时数据结构如何变化，位示图会看到二进制位的置 1 / 置 0，成组链接法会看到分组与超级块指针的迁移。</p>

  <div class="viz-toolbar">
    <div class="algo-tabs" role="tablist">
      <button type="button" class="algo-tab on" data-algo="table">空闲表法</button>
      <button type="button" class="algo-tab" data-algo="chain">空闲链表法</button>
      <button type="button" class="algo-tab" data-algo="bitmap">位示图法</button>
      <button type="button" class="algo-tab" data-algo="group">成组链接法</button>
    </div>
  </div>

  <div class="viz-inputs">
    <div class="viz-inputs-head"><span class="ic">⚙</span> 演示设置（固定示例）</div>
    <div class="f1-params">
      <div class="pi-row">前三种方法：磁盘 <b>16</b> 个块（0~15）· 空闲区 <b>[0,4)</b>、<b>[7,3)</b>、<b>[12,4)</b></div>
      <div class="pi-row">成组链接法：块 <b>20~34</b> · 每组最多 <b>4</b> 块 · 超级块保存当前组</div>
    </div>
    <div class="viz-note">上方磁盘条展示各块状态；下方展示当前方法的数据结构。空闲表按首次适应分配，空闲链表用头插法回收，位示图逐位更新，成组链接法重点观察链接块的装入与新建。</div>
  </div>

  <div class="viz-stage">
    <div class="stage-head">
      <span class="policy-name" id="freeName">空闲表法 Free List Table</span>
      <span class="clock">当前空闲块 <b id="freeCount">11</b></span>
    </div>
    <div style="padding:14px 16px 4px">
      <div class="col-title">磁盘块状态 Disk Blocks</div>
      <div id="diskGrid" class="f3-disk"></div>
    </div>
    <div class="f3-dsbox">
      <div id="dsBox"></div>
      <div class="f3-note" id="dsNote"></div>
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
  </div>

  <div class="viz-stats">
    <div class="stats-title">本步状态说明</div>
    <div class="step-desc" id="stepDesc">点击播放或下一步开始演示。</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>项目</th><th>当前值</th><th>说明</th></tr></thead>
        <tbody id="statBody"></tbody>
      </table>
    </div>
  </div>

  <div class="compare-area">
    <div class="stats-title">四种空闲空间管理方法对比</div>
    <div class="table-wrap">
      <table class="viz-table">
        <thead><tr><th>方法</th><th>空间开销</th><th>分配 / 回收效率</th><th>连续分配</th><th>主要特点</th></tr></thead>
        <tbody>
          <tr><td><strong>空闲表法</strong></td><td>每个空闲区一项</td><td>顺序扫描表项，O(n)</td><td>方便</td><td>适用于以连续分配为主的系统，需维护表的合并</td></tr>
          <tr><td><strong>空闲链表法</strong></td><td>每个空闲块一个指针</td><td>头插 / 摘链头，O(1)</td><td>不方便</td><td>简单但不能随机访问，需顺序遍历链表</td></tr>
          <tr><td><strong>位示图法</strong></td><td>每块 1 位，最省</td><td>扫描位串，快</td><td>方便</td><td>易找连续空闲块，位示图需常驻内存</td></tr>
          <tr><td><strong>成组链接法</strong></td><td>只在链接块中保存组信息</td><td>通常只在超级块中弹栈 / 压栈</td><td>较方便</td><td>UNIX 采用，兼顾大型磁盘与极少磁盘 I/O</td></tr>
        </tbody>
      </table>
    </div>
    <div class="compare-note">
      <div class="cn ok"><b>位示图</b>用一位代表一块，既省空间又能快速判断连续空闲区，是现代文件系统常用的做法。</div>
      <div class="cn"><b>成组链接法</b>把空闲块分组，每组首块保存下一组清单，平时只需在内存的超级块栈上操作，只有跨组时才读一次磁盘。</div>
      <div class="cn"><b>空闲表</b>与<b>空闲链表</b>分别代表“按区管理”和“按块管理”两种思路，前者便于连续分配，后者分配回收简单。</div>
    </div>
  </div>
</div>
"""
