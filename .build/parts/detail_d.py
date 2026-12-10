# -*- coding: utf-8 -*-
"""第四章 文件系统：ch4-1 / ch4-2 / ch4-3 详解页正文（HTML 片段）。图均为本地内联 SVG 绘制。"""

BODIES = {}

BODIES["ch4-1"] = r"""
<div class="panel">
<h2 class="sec">文件系统基础 · 一图解构"按名存取"</h2>

<figure>
<svg viewBox="0 0 860 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="文件名经目录项找到 inode 再定位数据块的过程">
  <defs>
    <marker id="d1a" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="d1b" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#3E8E5A"/></marker>
  </defs>
  <rect width="860" height="320" fill="#fff"/>
  <text x="430" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">用户给出文件名，系统如何找到文件内容？</text>

  <rect x="25" y="70" width="215" height="170" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="132" y="96" text-anchor="middle" font-size="14" font-weight="700" fill="#16467A">目录项（文件名 → 编号）</text>
  <g font-size="13" fill="#4A5568">
    <text x="45" y="128">文件名　　test.c</text>
    <text x="45" y="158">inode 号　　251</text>
    <text x="45" y="196" fill="#7A8699">目录内容 = 一组目录项</text>
    <text x="45" y="220" fill="#7A8699">"名字 + inode 号"</text>
  </g>

  <rect x="315" y="70" width="235" height="170" rx="10" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="2"/>
  <text x="432" y="96" text-anchor="middle" font-size="14" font-weight="700" fill="#2E6E43">inode #251（元数据 / FCB）</text>
  <g font-size="12.5" fill="#4A5568">
    <text x="335" y="126">类型 / 权限　　rwxr-xr-x</text>
    <text x="335" y="152">长度 / 时间　　4096 B / ...</text>
    <text x="335" y="178">链接计数　　　2</text>
    <text x="335" y="206" fill="#2E6E43" font-weight="700">i_block[] → 数据块地址</text>
  </g>

  <rect x="625" y="70" width="210" height="170" rx="10" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/>
  <text x="730" y="96" text-anchor="middle" font-size="14" font-weight="700" fill="#A96A17">数据区（文件数据块）</text>
  <g font-size="12" fill="#4A5568" text-anchor="middle">
    <rect x="645" y="112" width="52" height="40" rx="5" fill="#fff" stroke="#E8A33D"/><text x="671" y="137">块 1200</text>
    <rect x="705" y="112" width="52" height="40" rx="5" fill="#fff" stroke="#E8A33D"/><text x="731" y="137">块 1201</text>
    <rect x="755" y="112" width="52" height="40" rx="5" fill="#fff" stroke="#E8A33D"/><text x="781" y="137">块 1205</text>
    <text x="730" y="190">散落存放，靠 inode 中的</text>
    <text x="730" y="212">地址项定位并读出</text>
  </g>

  <path d="M240 155 L310 155" stroke="#1F5C99" stroke-width="2" marker-end="url(#d1a)" fill="none"/>
  <path d="M550 155 L620 155" stroke="#3E8E5A" stroke-width="2" marker-end="url(#d1b)" fill="none"/>
  <text x="275" y="145" text-anchor="middle" font-size="11.5" fill="#1F5C99">查目录</text>
  <text x="585" y="145" text-anchor="middle" font-size="11.5" fill="#3E8E5A">按地址读</text>

  <rect x="25" y="262" width="810" height="38" rx="8" fill="#F7F9FC" stroke="#E2E7EE"/>
  <text x="430" y="286" text-anchor="middle" font-size="13" fill="#4A5568">文件名与属性分离：目录项只管"名字 → inode 号"，属性与数据块地址集中在 inode，检索目录更快</text>
</svg>
<figcaption>按名存取的完整链条：目录项 → inode → 数据块</figcaption>
</figure>

<div class="def">
  <div class="label">文件与 inode</div>
  <strong>文件</strong>是具有文件名的一组相关元素的集合，在文件系统中是最大的数据单位，描述了一个对象集。<strong>FCB（文件控制块）</strong>与文件一一对应；把文件名与文件描述信息分开后，描述信息用<strong>索引结点 inode</strong>保存。inode 保存文件的元数据：类型、权限、长度、时间、数据块地址、链接计数等。Unix 类系统把"文件名"与"元数据"分开：文件名放在目录项里，元数据放在 inode 里。
</div>

<div class="grid">
  <div class="card">
    <h5>文件数据 <span class="tag">内容</span></h5>
    <p>真正的字节流，存放在若干磁盘数据块中，由 inode 的地址项定位。</p>
  </div>
  <div class="card">
    <h5>文件属性 <span class="tag g">元数据</span></h5>
    <p>文件名、类型、权限、长度、时间戳、数据块地址、链接计数等，构成文件的"档案"。</p>
  </div>
  <div class="card">
    <h5>inode <span class="tag r">索引结点</span></h5>
    <p>元数据单独成结构、按编号存放；目录项只留"文件名 + inode 号"，是快速检索的关键。</p>
  </div>
</div>
</div>

<div class="panel">
<h2 class="sec">文件的逻辑结构与物理结构</h2>

<div class="table-wrap">
<table>
<thead><tr><th>层次</th><th>分类</th><th>要点</th></tr></thead>
<tbody>
<tr><td rowspan="2"><strong>逻辑结构</strong><br>用户视角</td><td>无结构流式文件</td><td>字节流，无记录边界；读写以字节为单位，如 Unix 普通文件</td></tr>
<tr><td>有结构记录式文件</td><td>由若干逻辑记录组成，可按记录存取（定长记录 / 变长记录）</td></tr>
<tr><td rowspan="3"><strong>物理结构</strong><br>磁盘视角</td><td>连续分配</td><td>占用一组连续盘块；顺序访问与随机访问都快，但产生外部碎片、文件不易增长</td></tr>
<tr><td>链接分配</td><td>隐式链接：块内存放下一块指针，只能顺序访问；显式链接：用 FAT 表集中存指针，可随机访问但要查表</td></tr>
<tr><td>索引分配</td><td>为每个文件建索引块存数据块地址；支持随机访问、无外部碎片，大文件用多级 / 混合索引，索引块有空间开销</td></tr>
</tbody>
</table>
</div>

<figure>
<svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="连续分配、链接分配、索引分配三种物理结构对比">
  <defs>
    <marker id="d2a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#C25450"/></marker>
    <marker id="d2b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="300" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">三种物理分配方式：同一个 4 块文件如何存放</text>

  <rect x="20" y="42" width="265" height="34" rx="7" fill="#1F5C99"/>
  <text x="152" y="65" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">连续分配</text>
  <g fill="#E8F1F9" stroke="#1F5C99" stroke-width="1.5">
    <rect x="30" y="100" width="52" height="48" rx="5"/><rect x="88" y="100" width="52" height="48" rx="5"/>
    <rect x="146" y="100" width="52" height="48" rx="5"/><rect x="204" y="100" width="52" height="48" rx="5"/>
  </g>
  <g font-size="12.5" fill="#16467A" text-anchor="middle">
    <text x="56" y="129">10</text><text x="114" y="129">11</text><text x="172" y="129">12</text><text x="230" y="129">13</text>
  </g>
  <g font-size="12.5" fill="#4A5568">
    <text x="30" y="185">盘块号连续，顺序 / 随机访问都快</text>
    <text x="30" y="212" fill="#C25450">外部碎片多，文件不易动态增长</text>
  </g>

  <rect x="298" y="42" width="265" height="34" rx="7" fill="#C25450"/>
  <text x="430" y="65" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">链接分配（隐式）</text>
  <g font-size="12" fill="#fff" text-anchor="middle">
    <rect x="306" y="100" width="48" height="44" rx="5" fill="#C25450"/><text x="330" y="127">块10</text>
    <rect x="380" y="100" width="48" height="44" rx="5" fill="#C25450"/><text x="404" y="127">块25</text>
    <rect x="454" y="100" width="48" height="44" rx="5" fill="#C25450"/><text x="478" y="127">块7</text>
    <rect x="528" y="100" width="28" height="44" rx="5" fill="#C25450"/>
  </g>
  <text x="542" y="127" text-anchor="middle" font-size="11" fill="#fff">…</text>
  <path d="M354 122 L376 122" stroke="#C25450" stroke-width="2" marker-end="url(#d2a)" fill="none"/>
  <path d="M428 122 L450 122" stroke="#C25450" stroke-width="2" marker-end="url(#d2a)" fill="none"/>
  <path d="M502 122 L524 122" stroke="#C25450" stroke-width="2" marker-end="url(#d2a)" fill="none"/>
  <g font-size="12.5" fill="#4A5568">
    <text x="306" y="185">块内藏指针，无碎片、易增长</text>
    <text x="306" y="212" fill="#C25450">只能顺序访问；显式链接靠 FAT 表</text>
  </g>

  <rect x="576" y="42" width="264" height="34" rx="7" fill="#3E8E5A"/>
  <text x="708" y="65" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">索引分配</text>
  <rect x="586" y="98" width="96" height="52" rx="6" fill="#FBEFEF" stroke="#C25450" stroke-width="1.5"/>
  <text x="634" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#C25450">索引块</text>
  <text x="634" y="139" text-anchor="middle" font-size="11" fill="#7A8699">地址表</text>
  <g font-size="11.5" fill="#fff" text-anchor="middle">
    <rect x="724" y="88" width="106" height="24" rx="4" fill="#3E8E5A"/><text x="777" y="105">→ 块 10</text>
    <rect x="724" y="118" width="106" height="24" rx="4" fill="#3E8E5A"/><text x="777" y="135">→ 块 25</text>
    <rect x="724" y="148" width="106" height="24" rx="4" fill="#3E8E5A"/><text x="777" y="165">→ 块 7</text>
    <rect x="724" y="178" width="106" height="24" rx="4" fill="#3E8E5A"/><text x="777" y="195">→ 块 18</text>
  </g>
  <path d="M682 108 L720 100" stroke="#1F5C99" stroke-width="1.6" marker-end="url(#d2b)" fill="none"/>
  <path d="M682 118 L720 130" stroke="#1F5C99" stroke-width="1.6" marker-end="url(#d2b)" fill="none"/>
  <path d="M682 130 L720 160" stroke="#1F5C99" stroke-width="1.6" marker-end="url(#d2b)" fill="none"/>
  <path d="M682 140 L720 190" stroke="#1F5C99" stroke-width="1.6" marker-end="url(#d2b)" fill="none"/>
  <g font-size="12.5" fill="#4A5568">
    <text x="586" y="232">索引项即块地址，支持随机访问</text>
    <text x="586" y="258" fill="#2E6E43">多级 / 混合索引解决大文件容量</text>
  </g>

  <rect x="20" y="272" width="820" height="22" rx="6" fill="#F7F9FC" stroke="#E2E7EE"/>
  <text x="430" y="287" text-anchor="middle" font-size="12" fill="#7A8699">连续最快但碎片化；链接省空间却难随机访问；索引折中，是现代文件系统（inode 地址项）的主流</text>
</svg>
<figcaption>连续、链接、索引三种物理分配方式的可视化对比</figcaption>
</figure>

<div class="note">
  <span class="label">混合索引</span><br>
  小文件只用 inode 内的<strong>直接地址</strong>即可定位，零额外开销；文件变大时依次启用<strong>一级、二级、三级间接索引</strong>（索引块里再存地址），既保证小文件高效，又能表示很大的文件。这是 Unix / Linux inode 地址结构的经典设计。
</div>
</div>

<div class="panel">
<h2 class="sec">open / close：为什么需要"打开文件表"</h2>
<ol class="steps">
  <li><strong>open(路径名)</strong>：按路径逐层检索目录，找到目标目录项，取出 inode 号。</li>
  <li><strong>装入内存</strong>：把该 inode 的元数据复制到内存，建立<strong>系统打开文件表</strong>表项（也称"打开文件描述"），记录 inode 引用、当前读写位移、状态标志与引用计数。</li>
  <li><strong>返回 fd</strong>：在<strong>进程打开文件表</strong>中分配一项指向上述表项，返回的下标就是文件描述符 fd；此后 read / write / lseek 只用 fd，不必再查目录。</li>
  <li><strong>close(fd)</strong>：释放进程表项，系统表项引用计数减一；减到 0 时才把元数据写回外存 inode 并撤销表项。</li>
</ol>

<figure>
<svg viewBox="0 0 860 290" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="进程打开文件表、系统打开文件表与 inode 的关系">
  <defs>
    <marker id="d3a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="d3b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#3E8E5A"/></marker>
  </defs>
  <rect width="860" height="290" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">fd 只是"索引"，真正的文件状态在系统打开文件表</text>

  <rect x="20" y="52" width="215" height="170" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="128" y="78" text-anchor="middle" font-size="13.5" font-weight="700" fill="#16467A">进程打开文件表</text>
  <g font-size="12.5" fill="#4A5568">
    <rect x="36" y="96" width="182" height="34" rx="5" fill="#fff" stroke="#E2E7EE"/><text x="46" y="118">fd 3　→　表项 ①</text>
    <rect x="36" y="140" width="182" height="34" rx="5" fill="#fff" stroke="#E2E7EE"/><text x="46" y="162">fd 4　→　表项 ②</text>
    <rect x="36" y="184" width="182" height="26" rx="5" fill="#E8F1F9"/><text x="46" y="202" font-size="11.5" fill="#7A8699">fd 0/1/2：标准输入/输出/错</text>
  </g>

  <rect x="305" y="52" width="270" height="170" rx="10" fill="#FFF6E9" stroke="#E8A33D" stroke-width="2"/>
  <text x="440" y="78" text-anchor="middle" font-size="13.5" font-weight="700" fill="#A96A17">系统打开文件表（系统全局）</text>
  <g font-size="12" fill="#4A5568">
    <rect x="320" y="94" width="240" height="54" rx="6" fill="#fff" stroke="#E8A33D"/>
    <text x="332" y="114" font-weight="700" fill="#A96A17">① inode 251　位移 0　count=2</text>
    <text x="332" y="136" fill="#7A8699">dup / fork 后多个 fd 共享此表项</text>
    <rect x="320" y="158" width="240" height="54" rx="6" fill="#fff" stroke="#E8A33D"/>
    <text x="332" y="178" font-weight="700" fill="#A96A17">② inode 251　位移 4096　count=1</text>
    <text x="332" y="200" fill="#7A8699">再次 open → 独立表项、独立位移</text>
  </g>

  <rect x="650" y="72" width="190" height="130" rx="10" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="2"/>
  <text x="745" y="98" text-anchor="middle" font-size="13.5" font-weight="700" fill="#2E6E43">内存中的 inode 251</text>
  <g font-size="12" fill="#4A5568">
    <text x="668" y="126">权限 / 大小 / 时间</text>
    <text x="668" y="150">数据块地址表</text>
    <text x="668" y="176" fill="#2E6E43">close 时写回外存 inode</text>
  </g>

  <path d="M235 113 L300 121" stroke="#1F5C99" stroke-width="2" marker-end="url(#d3a)" fill="none"/>
  <path d="M235 157 L300 185" stroke="#1F5C99" stroke-width="2" marker-end="url(#d3a)" fill="none"/>
  <path d="M575 121 L645 126" stroke="#3E8E5A" stroke-width="2" marker-end="url(#d3b)" fill="none"/>
  <path d="M575 185 L645 154" stroke="#3E8E5A" stroke-width="2" marker-end="url(#d3b)" fill="none"/>

  <rect x="20" y="240" width="820" height="36" rx="8" fill="#F7F9FC" stroke="#E2E7EE"/>
  <text x="430" y="263" text-anchor="middle" font-size="12.5" fill="#4A5568">考点：两次 open 同一文件得到两个表项、读写位移各自独立；dup / fork 共享同一表项与同一位移</text>
</svg>
<figcaption>进程表 → 系统表 → inode：fd 只是进程表内的下标</figcaption>
</figure>
</div>

<div class="panel">
<h2 class="sec">文件共享与保护</h2>

<figure>
<svg viewBox="0 0 860 275" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="硬链接与软链接的本质区别">
  <defs>
    <marker id="d4a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="d4b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#C25450"/></marker>
  </defs>
  <rect width="860" height="275" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">硬链接 vs 软链接：删除原文件后谁还能访问？</text>

  <rect x="20" y="44" width="400" height="205" rx="10" fill="#E8F1F9" stroke="#1F5C99" stroke-width="2"/>
  <text x="220" y="70" text-anchor="middle" font-size="13.5" font-weight="700" fill="#16467A">硬链接：多个文件名 → 同一个 inode</text>
  <g font-size="12.5" fill="#fff" text-anchor="middle">
    <rect x="40" y="92" width="105" height="32" rx="5" fill="#1F5C99"/><text x="92" y="113">a.c（原名）</text>
    <rect x="40" y="160" width="105" height="32" rx="5" fill="#1F5C99"/><text x="92" y="181">b.c（硬链接）</text>
  </g>
  <rect x="200" y="110" width="120" height="64" rx="7" fill="#fff" stroke="#1F5C99" stroke-width="1.5"/>
  <text x="260" y="135" text-anchor="middle" font-size="12.5" font-weight="700" fill="#16467A">inode 251</text>
  <text x="260" y="158" text-anchor="middle" font-size="11.5" fill="#C25450">链接计数 = 2</text>
  <rect x="355" y="120" width="46" height="44" rx="5" fill="#fff" stroke="#1F5C99"/>
  <text x="378" y="147" text-anchor="middle" font-size="10.5" fill="#4A5568">数据块</text>
  <path d="M145 108 L196 130" stroke="#1F5C99" stroke-width="2" marker-end="url(#d4a)" fill="none"/>
  <path d="M145 176 L196 152" stroke="#1F5C99" stroke-width="2" marker-end="url(#d4a)" fill="none"/>
  <path d="M320 142 L351 142" stroke="#1F5C99" stroke-width="2" marker-end="url(#d4a)" fill="none"/>
  <text x="220" y="226" text-anchor="middle" font-size="12" fill="#4A5568">删 a.c：计数 2→1，数据仍可经 b.c 访问</text>

  <rect x="440" y="44" width="400" height="205" rx="10" fill="#FBEFEF" stroke="#C25450" stroke-width="2"/>
  <text x="640" y="70" text-anchor="middle" font-size="13.5" font-weight="700" fill="#C25450">软链接：独立文件，内容 = 目标路径</text>
  <g font-size="12.5" fill="#fff" text-anchor="middle">
    <rect x="460" y="92" width="105" height="32" rx="5" fill="#C25450"/><text x="512" y="113">s.c（链接文件）</text>
  </g>
  <rect x="610" y="84" width="205" height="50" rx="7" fill="#fff" stroke="#C25450" stroke-width="1.5"/>
  <text x="712" y="105" text-anchor="middle" font-size="12" font-weight="700" fill="#C25450">inode 300（独立）</text>
  <text x="712" y="125" text-anchor="middle" font-size="11.5" fill="#7A8699">内容：/home/u/a.c</text>
  <rect x="610" y="170" width="205" height="40" rx="7" fill="#fff" stroke="#1F5C99" stroke-dasharray="5 3"/>
  <text x="712" y="195" text-anchor="middle" font-size="12" fill="#1F5C99">目标 a.c（可能被删除）</text>
  <path d="M565 108 L606 108" stroke="#C25450" stroke-width="2" marker-end="url(#d4b)" fill="none"/>
  <path d="M712 134 L712 166" stroke="#C25450" stroke-width="2" stroke-dasharray="5 3" marker-end="url(#d4b)" fill="none"/>
  <text x="640" y="232" text-anchor="middle" font-size="12" fill="#4A5568">删目标：路径失效，s.c 成为"悬空链接"</text>
</svg>
<figcaption>硬链接共享 inode；软链接保存路径，目标删除后悬空</figcaption>
</figure>

<div class="table-wrap">
<table>
<thead><tr><th>对比项</th><th>硬链接</th><th>软链接（符号链接）</th></tr></thead>
<tbody>
<tr><td><strong>本质</strong></td><td>多个目录项指向同一 inode，无独立文件</td><td>独立文件，有自己的 inode，内容为目标路径字符串</td></tr>
<tr><td><strong>删除原文件</strong></td><td>链接数减一，减到 0 才释放数据，仍可访问</td><td>链接悬空，指向无效路径，访问失败</td></tr>
<tr><td><strong>跨文件系统</strong></td><td>一般不能（inode 号只在所属文件系统内唯一）</td><td>可以（路径可跨分区、跨主机）</td></tr>
<tr><td><strong>目录</strong></td><td>通常不允许对目录建立（防止成环）</td><td>可以指向目录</td></tr>
<tr><td><strong>空间开销</strong></td><td>仅增加一个目录项</td><td>额外占用一个 inode 与存放路径的数据块</td></tr>
</tbody>
</table>
</div>

<div class="trap">
  <span class="label">易错点</span><br>
  硬链接"增加链接计数"而<strong>不复制数据</strong>；软链接拥有<strong>独立 inode</strong>，所以删除软链接本身不影响目标，删除目标才会让软链接悬空。判断"删了原文件还能不能访问"是最高频考点。
</div>

<div class="ok">
  <span class="label">要点</span><br>
  文件保护常用手段：<strong>访问控制权限位</strong>（Unix 用 rwx 三位 × 属主/同组/其他）、<strong>访问控制表 ACL</strong>（为不同用户/组分别授权）、口令与加密。打开文件时先做权限检查，通过后才返回 fd。
</div>
</div>
"""

BODIES["ch4-2"] = r"""
<div class="panel">
<h2 class="sec">目录 · 按名存取的"地图"及其演进</h2>

<div class="def">
  <div class="label">目录</div>
  文件目录是文件控制块（FCB）的集合，一个 FCB 就是一个文件目录项；目录本质是<strong>一种特殊文件</strong>，其内容是若干目录项（文件名 → inode 号）。目录把"名字"翻译成"文件的物理位置"，实现按名存取。
</div>

<figure>
<svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="单级、两级、树形目录结构演进对比">
  <defs>
    <marker id="e1a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="300" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">目录结构的演进：从"一张表"到"一棵树"</text>

  <text x="152" y="52" text-anchor="middle" font-size="13.5" font-weight="700" fill="#C25450">单级目录</text>
  <rect x="35" y="66" width="235" height="160" rx="8" fill="#FBEFEF" stroke="#C25450" stroke-width="1.5"/>
  <rect x="48" y="78" width="209" height="26" rx="4" fill="#C25450"/>
  <text x="152" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">根目录表（全系统唯一）</text>
  <g font-size="12" fill="#4A5568">
    <text x="60" y="126">a.c　　　inode 12</text>
    <text x="60" y="155">b.c　　　inode 18</text>
    <text x="60" y="184">report　inode 25</text>
    <text x="60" y="213">…　　　不能重名</text>
  </g>
  <text x="152" y="252" text-anchor="middle" font-size="11.5" fill="#7A8699">简单，但重名冲突、检索慢、无法分类</text>

  <text x="430" y="52" text-anchor="middle" font-size="13.5" font-weight="700" fill="#E8A33D">两级目录</text>
  <rect x="365" y="66" width="130" height="30" rx="6" fill="#E8A33D"/>
  <text x="430" y="87" text-anchor="middle" font-size="12.5" font-weight="700" fill="#fff">主目录（用户表）</text>
  <path d="M400 96 L360 124 M460 96 L500 124" stroke="#E8A33D" stroke-width="2" marker-end="url(#e1a)" fill="none"/>
  <g font-size="12" text-anchor="middle">
    <rect x="300" y="128" width="115" height="28" rx="5" fill="#fff" stroke="#E8A33D"/><text x="358" y="147" fill="#A96A17">用户 u1</text>
    <rect x="445" y="128" width="115" height="28" rx="5" fill="#fff" stroke="#E8A33D"/><text x="503" y="147" fill="#A96A17">用户 u2</text>
  </g>
  <g font-size="11.5" fill="#4A5568" text-anchor="middle">
    <rect x="300" y="174" width="115" height="52" rx="5" fill="#FFF6E9" stroke="#E2E7EE"/>
    <text x="358" y="194">a.c　　b.c</text><text x="358" y="214">test.c</text>
    <rect x="445" y="174" width="115" height="52" rx="5" fill="#FFF6E9" stroke="#E2E7EE"/>
    <text x="503" y="194">a.c　　c.c</text><text x="503" y="214">mail</text>
  </g>
  <text x="430" y="252" text-anchor="middle" font-size="11.5" fill="#7A8699">不同用户可同名；但仍不便分类与共享</text>

  <text x="700" y="52" text-anchor="middle" font-size="13.5" font-weight="700" fill="#3E8E5A">树形目录</text>
  <g font-size="11.5" text-anchor="middle" fill="#fff">
    <rect x="665" y="66" width="70" height="26" rx="5" fill="#3E8E5A"/><text x="700" y="84" font-weight="700">/ (根)</text>
    <rect x="585" y="116" width="70" height="26" rx="5" fill="#3E8E5A"/><text x="620" y="134">home</text>
    <rect x="670" y="116" width="62" height="26" rx="5" fill="#3E8E5A"/><text x="701" y="134">usr</text>
    <rect x="740" y="116" width="54" height="26" rx="5" fill="#3E8E5A"/><text x="767" y="134">etc</text>
    <rect x="585" y="166" width="70" height="26" rx="5" fill="#3E8E5A"/><text x="620" y="184">stu</text>
    <rect x="670" y="166" width="62" height="26" rx="5" fill="#3E8E5A"/><text x="701" y="184">bin</text>
    <rect x="578" y="214" width="84" height="24" rx="4" fill="#fff" stroke="#3E8E5A"/><text x="620" y="231" fill="#2E6E43">a.c</text>
    <rect x="578" y="246" width="84" height="24" rx="4" fill="#fff" stroke="#3E8E5A"/><text x="620" y="263" fill="#2E6E43">docs</text>
  </g>
  <g stroke="#3E8E5A" stroke-width="1.6" marker-end="url(#e1a)" fill="none">
    <path d="M695 92 L625 112"/><path d="M700 92 L700 112"/><path d="M705 92 L763 112"/>
    <path d="M620 142 L620 162"/><path d="M701 142 L701 162"/>
    <path d="M610 192 L600 210"/><path d="M630 192 L635 240"/>
  </g>
  <text x="770" y="252" text-anchor="middle" font-size="11.5" fill="#7A8699">路径唯一、层次清晰</text>
</svg>
<figcaption>单级 → 两级 → 树形：解决重名、便于管理与定位</figcaption>
</figure>

<div class="grid">
  <div class="card">
    <h5>单级目录 <span class="tag r">最简单</span></h5>
    <p>全系统一张目录表，实现简单；但不允许重名、文件多时检索慢、不便于分类与共享。</p>
  </div>
  <div class="card">
    <h5>两级目录 <span class="tag">主目录 + 用户目录</span></h5>
    <p>为每个用户建一个目录，解决不同用户之间的重名问题；但用户内部仍不便分类，文件共享困难。</p>
  </div>
  <div class="card">
    <h5>树形目录 <span class="tag g">主流</span></h5>
    <p>层次清晰，用路径名唯一定位文件，支持当前目录 / 工作目录与相对路径；不便共享（需链接形成无环图）。</p>
  </div>
</div>
</div>

<div class="panel">
<h2 class="sec">树形目录的路径与目录操作</h2>

<figure>
<svg viewBox="0 0 860 290" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="树形目录中的绝对路径、相对路径与目录项结构">
  <defs>
    <marker id="e2a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="290" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">用路径定位文件：绝对路径与相对路径</text>

  <g font-size="12" text-anchor="middle" fill="#fff">
    <rect x="165" y="46" width="64" height="28" rx="5" fill="#1F5C99"/><text x="197" y="65" font-weight="700">/ 根</text>
    <rect x="80" y="100" width="68" height="26" rx="5" fill="#1F5C99"/><text x="114" y="118">home</text>
    <rect x="163" y="100" width="60" height="26" rx="5" fill="#1F5C99"/><text x="193" y="118">etc</text>
    <rect x="238" y="100" width="60" height="26" rx="5" fill="#1F5C99"/><text x="268" y="118">usr</text>
    <rect x="80" y="154" width="68" height="26" rx="5" fill="#3E8E5A"/><text x="114" y="172">stu ←当前</text>
    <rect x="238" y="154" width="60" height="26" rx="5" fill="#1F5C99"/><text x="268" y="172">bin</text>
    <rect x="58" y="210" width="52" height="24" rx="4" fill="#fff" stroke="#3E8E5A"/><text x="84" y="227" fill="#2E6E43">a.c</text>
    <rect x="120" y="210" width="52" height="24" rx="4" fill="#fff" stroke="#3E8E5A"/><text x="146" y="227" fill="#2E6E43">docs</text>
  </g>
  <g stroke="#1F5C99" stroke-width="1.6" marker-end="url(#e2a)" fill="none">
    <path d="M185 74 L120 96"/><path d="M195 74 L193 96"/><path d="M205 74 L263 96"/>
    <path d="M114 126 L114 150"/><path d="M268 126 L268 150"/>
    <path d="M100 180 L84 206"/><path d="M130 180 L146 206"/>
  </g>

  <rect x="330" y="44" width="510" height="212" rx="10" fill="#F7F9FC" stroke="#E2E7EE"/>
  <g font-size="13" fill="#4A5568">
    <text x="352" y="76" font-weight="700" fill="#16467A">绝对路径（从根出发）</text>
    <text x="366" y="103" font-family="monospace" fill="#1B2430">/home/stu/a.c</text>
    <text x="352" y="140" font-weight="700" fill="#2E6E43">相对路径（从当前目录 /home/stu 出发）</text>
    <text x="366" y="167" font-family="monospace" fill="#1B2430">docs/t.txt　　　../stu/a.c</text>
  </g>
  <rect x="350" y="186" width="470" height="52" rx="7" fill="#E8F1F9" stroke="#1F5C99"/>
  <g font-size="12.5" fill="#4A5568">
    <text x="366" y="207" font-weight="700" fill="#16467A">目录项结构：文件名 ｜ inode 号</text>
    <text x="366" y="228" font-family="monospace">a.c ｜ 251　　docs ｜ 308　　. ｜ 本目录　.. ｜ 父目录</text>
  </g>
</svg>
<figcaption>路径名唯一定位文件；"." 与 ".." 是目录中两个特殊目录项</figcaption>
</figure>

<ol class="steps">
  <li><strong>创建目录 mkdir</strong>：在父目录中新增一个目录项，并为新目录分配 inode 与数据块（存放其自身的目录项）。</li>
  <li><strong>删除目录 rmdir</strong>：仅允许删除<strong>空目录</strong>；回收 inode 与数据块，并从父目录移除对应目录项。</li>
  <li><strong>打开 / 读目录</strong>：目录可像文件一样被 open，用 readdir / getdents 逐项读出其中的目录项。</li>
  <li><strong>改变当前目录 chdir</strong>：更新进程的当前目录指针，使相对路径有解析起点。</li>
  <li><strong>重命名 rename</strong>：修改目录项中的文件名；在同一文件系统内通常只是改目录项，不搬动文件数据。</li>
</ol>

<div class="warn">
  <span class="label">注意</span><br>
  删除非空目录需先递归删除其中内容。目录树中<strong>不能出现环</strong>：只有根目录的父目录指向自己（.. 指向 /）；若允许对目录建立硬链接，就可能形成环导致路径查找无限循环，这也是普通用户不能对目录建硬链接的原因。
</div>
</div>

<div class="panel">
<h2 class="sec">无环图目录与共享</h2>

<figure>
<svg viewBox="0 0 860 255" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="无环图目录中硬链接共享与软链接指向示意">
  <defs>
    <marker id="e3a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#1F5C99"/></marker>
    <marker id="e3b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#C25450"/></marker>
  </defs>
  <rect width="860" height="255" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">无环图目录：允许一个文件有多个父目录（链接共享）</text>

  <g font-size="12" text-anchor="middle" fill="#fff">
    <rect x="385" y="46" width="78" height="28" rx="5" fill="#1F5C99"/><text x="424" y="65" font-weight="700">/ 根</text>
    <rect x="210" y="110" width="90" height="28" rx="5" fill="#1F5C99"/><text x="255" y="129">/proj1</text>
    <rect x="545" y="110" width="90" height="28" rx="5" fill="#1F5C99"/><text x="590" y="129">/proj2</text>
    <rect x="170" y="185" width="130" height="34" rx="5" fill="#E8F1F9" stroke="#1F5C99"/><text x="235" y="207" fill="#16467A">report.c（原名）</text>
    <rect x="505" y="185" width="130" height="34" rx="5" fill="#E8F1F9" stroke="#1F5C99"/><text x="570" y="207" fill="#16467A">copy.c（硬链接）</text>
    <rect x="650" y="185" width="120" height="34" rx="5" fill="#FBEFEF" stroke="#C25450"/><text x="710" y="207" fill="#C25450">link.c（软链接）</text>
  </g>
  <g stroke="#1F5C99" stroke-width="1.8" marker-end="url(#e3a)" fill="none">
    <path d="M405 74 L265 106"/><path d="M445 74 L580 106"/>
    <path d="M240 138 L235 181"/><path d="M570 138 L570 181"/>
  </g>
  <path d="M650 202 L304 202" stroke="#C25450" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#e3b)" fill="none"/>
  <text x="355" y="246" text-anchor="middle" font-size="11.5" fill="#C25450">虚线：软链接保存路径 /proj1/report.c</text>
  <text x="700" y="246" text-anchor="middle" font-size="11.5" fill="#1F5C99">report.c 与 copy.c 共享 inode（计数 2）</text>
</svg>
<figcaption>无环图目录：两条实线共享同一 inode（硬链接），红色虚线是保存路径的软链接</figcaption>
</figure>

<div class="table-wrap">
<table>
<thead><tr><th>对比项</th><th>硬链接</th><th>软链接（符号链接）</th></tr></thead>
<tbody>
<tr><td><strong>本质</strong></td><td>多个目录项指向同一 inode</td><td>独立文件，内容为目标文件的路径</td></tr>
<tr><td><strong>跨文件系统</strong></td><td>一般不能</td><td>可以</td></tr>
<tr><td><strong>原文件删除后</strong></td><td>链接仍可访问（计数未清零）</td><td>链接悬空，指向无效路径</td></tr>
<tr><td><strong>占用</strong></td><td>增加一个目录项，链接计数 +1</td><td>额外 inode + 路径数据块</td></tr>
</tbody>
</table>
</div>

<div class="trap">
  <span class="label">易错点</span><br>
  无环图目录通过<strong>链接共享</strong>让同一文件出现在多处，但必须保证图中<strong>无环</strong>：利用索引结点实现共享并设置链接计数 count，删除共享结点时要正确维护 count，计数为 0 才真正删除文件；否则会留下"悬空指针"或造成查找死循环。
</div>
</div>
"""

BODIES["ch4-3"] = r"""
<div class="panel">
<h2 class="sec">文件系统实现 · 磁盘上的布局</h2>

<figure>
<svg viewBox="0 0 860 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="经典文件系统磁盘布局与 ext4 块组结构">
  <rect width="860" height="300" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">文件系统怎样把磁盘"分区而治"</text>

  <text x="30" y="52" font-size="13" font-weight="700" fill="#16467A">① 经典连续布局（一个分区内部）</text>
  <rect x="30" y="64" width="70" height="56" fill="#FFF6E9" stroke="#E8A33D" stroke-width="1.5"/>
  <rect x="100" y="64" width="90" height="56" fill="#FBEFEF" stroke="#C25450" stroke-width="1.5"/>
  <rect x="190" y="64" width="200" height="56" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="1.5"/>
  <rect x="390" y="64" width="440" height="56" fill="#E8F1F9" stroke="#1F5C99" stroke-width="1.5"/>
  <g font-size="12.5" font-weight="700" text-anchor="middle">
    <text x="65" y="96" fill="#A96A17">引导块</text>
    <text x="145" y="96" fill="#C25450">超级块</text>
    <text x="290" y="96" fill="#2E6E43">inode 区</text>
    <text x="610" y="96" fill="#16467A">数据区</text>
  </g>
  <g font-size="11.5" fill="#7A8699">
    <text x="30" y="140">开机引导程序</text>
    <text x="100" y="140">文件系统全局参数</text>
    <text x="200" y="140">所有 inode（各文件元数据 / 地址表）</text>
    <text x="430" y="140">文件数据块 + 目录文件中的目录项</text>
  </g>

  <text x="30" y="182" font-size="13" font-weight="700" fill="#16467A">② ext4 把分区再切成多个块组（block group），每组自带管理信息</text>
  <rect x="30" y="196" width="80" height="50" fill="#FBEFEF" stroke="#C25450" stroke-width="1.5"/>
  <rect x="110" y="196" width="95" height="50" fill="#FBEFEF" stroke="#C25450" stroke-width="1.5"/>
  <rect x="205" y="196" width="75" height="50" fill="#E8F1F9" stroke="#1F5C99" stroke-width="1.5"/>
  <rect x="280" y="196" width="80" height="50" fill="#E8F1F9" stroke="#1F5C99" stroke-width="1.5"/>
  <rect x="360" y="196" width="170" height="50" fill="#ECF5EE" stroke="#3E8E5A" stroke-width="1.5"/>
  <rect x="530" y="196" width="300" height="50" fill="#FFF6E9" stroke="#E8A33D" stroke-width="1.5"/>
  <g font-size="11" font-weight="700" text-anchor="middle" fill="#4A5568">
    <text x="70" y="226">超级块</text>
    <text x="158" y="226">组描述符</text>
    <text x="242" y="226">块位图</text>
    <text x="320" y="226">inode位图</text>
    <text x="445" y="226">inode 表</text>
    <text x="680" y="226">数据块区</text>
  </g>
  <rect x="30" y="260" width="800" height="26" rx="6" fill="#F7F9FC" stroke="#E2E7EE"/>
  <text x="430" y="277" text-anchor="middle" font-size="12" fill="#4A5568">超级块损坏 → 整个文件系统无法识别；块位图 / inode 位图记录本组空闲资源</text>
</svg>
<figcaption>上：引导块 / 超级块 / inode 区 / 数据区；下：ext4 块组内更细的布局</figcaption>
</figure>

<div class="def">
  <div class="label">超级块与 inode 区</div>
  <strong>引导块</strong>存放引导程序；<strong>超级块</strong>记录文件系统的全局参数（块大小、inode 总数、空闲块数、空闲 inode 数、魔数等），是文件系统的"总目录"；<strong>inode 区</strong>集中存放所有 inode；<strong>数据区</strong>存放文件数据块和作为文件存在的目录项。
</div>

<div class="note">
  <span class="label">要点</span><br>
  格式化（mkfs）时就把磁盘划分成上述区域并写空 inode / 位图。访问任何文件都从超级块入手：先由路径找到 inode 号，再据此定位 inode 在磁盘上的位置，最后按地址项读数据块。
</div>
</div>

<div class="panel">
<h2 class="sec">空闲空间管理：怎样找到"空盘块"</h2>

<figure>
<svg viewBox="0 0 860 270" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="位示图与成组链接法示意">
  <defs>
    <marker id="f1a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="270" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">位示图：一位对应一个盘块</text>

  <g font-size="11.5" text-anchor="middle" font-weight="700">
    <g fill="#3E8E5A">
      <rect x="45" y="52" width="36" height="36" rx="4" fill="#ECF5EE" stroke="#3E8E5A"/><text x="63" y="76" fill="#2E6E43">0</text>
      <rect x="89" y="52" width="36" height="36" rx="4" fill="#ECF5EE" stroke="#3E8E5A"/><text x="107" y="76" fill="#2E6E43">0</text>
      <rect x="177" y="52" width="36" height="36" rx="4" fill="#ECF5EE" stroke="#3E8E5A"/><text x="195" y="76" fill="#2E6E43">0</text>
      <rect x="221" y="52" width="36" height="36" rx="4" fill="#ECF5EE" stroke="#3E8E5A"/><text x="239" y="76" fill="#2E6E43">0</text>
      <rect x="353" y="52" width="36" height="36" rx="4" fill="#ECF5EE" stroke="#3E8E5A"/><text x="371" y="76" fill="#2E6E43">0</text>
      <rect x="441" y="52" width="36" height="36" rx="4" fill="#ECF5EE" stroke="#3E8E5A"/><text x="459" y="76" fill="#2E6E43">0</text>
      <rect x="485" y="52" width="36" height="36" rx="4" fill="#ECF5EE" stroke="#3E8E5A"/><text x="503" y="76" fill="#2E6E43">0</text>
    </g>
    <g fill="#C25450">
      <rect x="133" y="52" width="36" height="36" rx="4" fill="#FBEFEF" stroke="#C25450"/><text x="151" y="76" fill="#C25450">1</text>
      <rect x="265" y="52" width="36" height="36" rx="4" fill="#FBEFEF" stroke="#C25450"/><text x="283" y="76" fill="#C25450">1</text>
      <rect x="309" y="52" width="36" height="36" rx="4" fill="#FBEFEF" stroke="#C25450"/><text x="327" y="76" fill="#C25450">1</text>
      <rect x="397" y="52" width="36" height="36" rx="4" fill="#FBEFEF" stroke="#C25450"/><text x="415" y="76" fill="#C25450">1</text>
      <rect x="529" y="52" width="36" height="36" rx="4" fill="#FBEFEF" stroke="#C25450"/><text x="547" y="76" fill="#C25450">1</text>
    </g>
  </g>
  <g font-size="10" fill="#7A8699" text-anchor="middle">
    <text x="63" y="103">0</text><text x="107" y="103">1</text><text x="151" y="103">2</text><text x="195" y="103">3</text>
    <text x="239" y="103">4</text><text x="283" y="103">5</text><text x="327" y="103">6</text><text x="371" y="103">7</text>
    <text x="415" y="103">8</text><text x="459" y="103">9</text><text x="503" y="103">10</text><text x="547" y="103">11</text>
  </g>
  <g font-size="12" fill="#4A5568">
    <rect x="45" y="122" width="16" height="16" rx="3" fill="#ECF5EE" stroke="#3E8E5A"/><text x="68" y="135">0 = 空闲（可分配）</text>
    <rect x="215" y="122" width="16" height="16" rx="3" fill="#FBEFEF" stroke="#C25450"/><text x="238" y="135">1 = 已占用</text>
  </g>
  <rect x="40" y="156" width="530" height="52" rx="7" fill="#F7F9FC" stroke="#E2E7EE"/>
  <g font-size="12" fill="#4A5568">
    <text x="56" y="178" font-weight="700" fill="#16467A">块号 = 字号 × 字长 + 位号</text>
    <text x="56" y="198">分配：找第一个 0 并置 1；回收：把对应位清 0</text>
  </g>

  <rect x="600" y="44" width="240" height="164" rx="10" fill="#FFF6E9" stroke="#E8A33D" stroke-width="1.5"/>
  <text x="720" y="68" text-anchor="middle" font-size="13" font-weight="700" fill="#A96A17">成组链接法（UNIX）</text>
  <g font-size="11.5" text-anchor="middle" fill="#4A5568">
    <rect x="630" y="82" width="180" height="28" rx="5" fill="#fff" stroke="#E8A33D"/><text x="720" y="101">超级块：空闲块栈</text>
    <rect x="630" y="124" width="180" height="28" rx="5" fill="#fff" stroke="#E8A33D"/><text x="720" y="143">第 1 组：100 个空闲块</text>
    <rect x="630" y="166" width="180" height="28" rx="5" fill="#fff" stroke="#E8A33D"/><text x="720" y="185">第 2 组：100 个空闲块</text>
  </g>
  <g stroke="#E8A33D" stroke-width="1.8" marker-end="url(#f1a)" fill="none">
    <path d="M720 110 L720 120"/><path d="M720 152 L720 162"/>
  </g>
  <text x="720" y="222" text-anchor="middle" font-size="11.5" fill="#7A8699">组内首块存下一组的块号与块数</text>

  <rect x="40" y="230" width="800" height="28" rx="6" fill="#F7F9FC" stroke="#E2E7EE"/>
  <text x="440" y="249" text-anchor="middle" font-size="12" fill="#4A5568">位示图可整体放入内存，查找快、占用小；成组链接只占少量盘块，适合大容量磁盘</text>
</svg>
<figcaption>左：位示图逐位标记盘块；右：成组链接把空闲块分组串联</figcaption>
</figure>

<div class="table-wrap">
<table>
<thead><tr><th>方法</th><th>原理</th><th>特点</th></tr></thead>
<tbody>
<tr><td><strong>空闲表</strong></td><td>记录每个连续空闲区的起始块号与长度</td><td>适合连续分配，可用首次适应 / 最佳适应；表可能很大</td></tr>
<tr><td><strong>空闲链表</strong></td><td>把空闲块串成链，分配时从链头摘下</td><td>实现简单，但不能随机访问，链本身也要占盘块</td></tr>
<tr><td><strong>位示图</strong></td><td>每位对应一盘块，0 空闲 / 1 占用</td><td>占用空间小、可驻留内存、易查找，应用最广</td></tr>
<tr><td><strong>成组链接</strong></td><td>空闲块分组，组间用指针链接，首组常驻超级块</td><td>UNIX 经典方案：兼顾大容量与分配效率</td></tr>
</tbody>
</table>
</div>
</div>

<div class="panel">
<h2 class="sec">虚拟文件系统 VFS 与挂载 mount</h2>

<figure>
<svg viewBox="0 0 860 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="VFS 向上提供统一接口向下屏蔽具体文件系统差异">
  <defs>
    <marker id="f2a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#1F5C99"/></marker>
  </defs>
  <rect width="860" height="240" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">VFS：统一接口 + 多态落地</text>

  <rect x="330" y="42" width="200" height="34" rx="7" fill="#E8F1F9" stroke="#1F5C99"/>
  <text x="430" y="65" text-anchor="middle" font-size="13" font-weight="700" fill="#16467A">用户进程 open / read / write</text>
  <path d="M430 76 L430 100" stroke="#1F5C99" stroke-width="2" marker-end="url(#f2a)" fill="none"/>
  <rect x="310" y="104" width="240" height="32" rx="7" fill="#E8F1F9" stroke="#1F5C99"/>
  <text x="430" y="126" text-anchor="middle" font-size="12.5" font-weight="700" fill="#16467A">系统调用接口（统一文件操作）</text>
  <path d="M430 136 L430 156" stroke="#1F5C99" stroke-width="2" marker-end="url(#f2a)" fill="none"/>
  <rect x="290" y="160" width="280" height="44" rx="9" fill="#1F5C99"/>
  <text x="430" y="180" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">VFS 虚拟文件系统层</text>
  <text x="430" y="197" text-anchor="middle" font-size="11" fill="#CFE2F3">super_block / inode / dentry / file</text>

  <g stroke="#1F5C99" stroke-width="1.8" marker-end="url(#f2a)" fill="none">
    <path d="M340 204 L150 224"/><path d="M395 204 L320 224"/>
    <path d="M465 204 L540 224"/><path d="M520 204 L710 224"/>
  </g>
  <g font-size="11.5" text-anchor="middle" fill="#4A5568">
    <text x="125" y="236">ext4</text>
    <text x="320" y="236">FAT32 / exFAT</text>
    <text x="540" y="236">NTFS</text>
    <text x="715" y="236">proc / sysfs</text>
  </g>
</svg>
<figcaption>VFS 屏蔽 ext4、FAT、NTFS、proc 等差异，向上提供统一视图</figcaption>
</figure>

<figure>
<svg viewBox="0 0 860 265" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="把 U 盘文件系统挂载到目录树的挂载点示意">
  <defs>
    <marker id="f3a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#C25450"/></marker>
  </defs>
  <rect width="860" height="265" fill="#fff"/>
  <text x="430" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1B2430">mount：把一个文件系统接到目录树的某个挂载点</text>

  <text x="215" y="50" text-anchor="middle" font-size="12.5" font-weight="700" fill="#16467A">根文件系统（ext4）的目录树</text>
  <g font-size="12" text-anchor="middle" fill="#fff">
    <rect x="175" y="62" width="80" height="28" rx="5" fill="#1F5C99"/><text x="215" y="81" font-weight="700">/ 根</text>
    <rect x="115" y="108" width="60" height="26" rx="5" fill="#1F5C99"/><text x="145" y="126">bin</text>
    <rect x="185" y="108" width="60" height="26" rx="5" fill="#1F5C99"/><text x="215" y="126">home</text>
    <rect x="255" y="108" width="60" height="26" rx="5" fill="#1F5C99"/><text x="285" y="126">usr</text>
    <rect x="175" y="152" width="80" height="30" rx="5" fill="#FBEFEF" stroke="#C25450" stroke-width="2"/>
    <text x="215" y="172" fill="#C25450" font-weight="700">/mnt/usb</text>
  </g>
  <g stroke="#1F5C99" stroke-width="1.6" fill="none">
    <path d="M205 90 L150 104"/><path d="M215 90 L215 104"/><path d="M225 90 L280 104"/><path d="M215 134 L215 148"/>
  </g>
  <text x="215" y="205" text-anchor="middle" font-size="11.5" fill="#C25450">挂载点：原本是空目录，挂载后其内容被"遮盖"</text>

  <text x="650" y="50" text-anchor="middle" font-size="12.5" font-weight="700" fill="#A96A17">U 盘上的 FAT 文件系统</text>
  <rect x="500" y="70" width="300" height="120" rx="10" fill="#FFF6E9" stroke="#E8A33D" stroke-width="1.5"/>
  <text x="650" y="94" text-anchor="middle" font-size="12.5" font-weight="700" fill="#A96A17">FAT 卷的根目录</text>
  <g font-size="12" fill="#4A5568">
    <text x="530" y="124">a.txt　　b.mp4</text>
    <text x="530" y="150">photos/　readme.md</text>
    <text x="530" y="176" fill="#7A8699">/dev/sdb1（设备文件）</text>
  </g>

  <path d="M500 156 L300 168" stroke="#C25450" stroke-width="2.2" marker-end="url(#f3a)" fill="none"/>
  <rect x="315" y="118" width="180" height="26" rx="5" fill="#fff" stroke="#C25450"/>
  <text x="405" y="136" text-anchor="middle" font-size="11.5" fill="#C25450" font-family="monospace">mount /dev/sdb1 /mnt/usb</text>

  <rect x="40" y="226" width="780" height="28" rx="6" fill="#F7F9FC" stroke="#E2E7EE"/>
  <text x="430" y="245" text-anchor="middle" font-size="12" fill="#4A5568">挂载后访问 /mnt/usb/a.txt → VFS 转发给 FAT 驱动；umount 后挂载点恢复原内容</text>
</svg>
<figcaption>mount 把 FAT 卷接到 /mnt/usb，随后路径访问由 VFS 转发到具体驱动</figcaption>
</figure>

<div class="grid">
  <div class="card">
    <h5>四大对象 <span class="tag">VFS</span></h5>
    <p><code>super_block</code>（已挂载文件系统）、<code>inode</code>（文件元数据）、<code>dentry</code>（目录项）、<code>file</code>（打开的文件实例），各自配一组操作函数表。</p>
  </div>
  <div class="card">
    <h5>统一视图 <span class="tag g">屏蔽差异</span></h5>
    <p>VFS 隐藏本地存储设备与远程网络存储设备等硬件细节，把文件系统操作与具体细节分离；上层只调用统一接口，VFS 通过函数指针分派到具体文件系统；新增文件系统只要实现规定的操作集并注册即可。</p>
  </div>
  <div class="card">
    <h5>挂载 <span class="tag r">mount</span></h5>
    <p>把设备上的文件系统关联到目录树中的挂载点；同一设备可挂到不同目录，卸载后挂载点原有内容重现。</p>
  </div>
</div>

<div class="ok">
  <span class="label">要点</span><br>
  文件描述符 fd → 系统打开文件表 → <code>file</code> 对象 → <code>dentry</code> → <code>inode</code> → 具体文件系统驱动 → 磁盘块。理解这条链，就把"文件基础、目录、文件系统实现"三节串成了一条线。
</div>
</div>
"""
