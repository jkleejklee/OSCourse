# 内容编写规范（子代理必读）

你要为 408 考研操作系统静态网站生产内容数据文件。每个文件是一个 Python 模块，形如：

```python
# -*- coding: utf-8 -*-
BODIES = {}
BODIES["chX-Y"] = r"""<HTML片段>"""
```

## 一、总体要求
- 全部中文；术语可带英文缩写（如 PCB、LRU、VFS）。
- 内容必须与知识点的考纲范围严格对应，不得张冠李戴。
- 不编造事实：命令行、系统调用名、内核函数名、API 名称必须真实存在且准确。不确定的宁可不写。
- 不写"资料来源""参考了某某"之类说明文字。
- HTML 片段只用下面列出的 class（来自 assets/common.css），不要自造 class，不要写 <style> 或 <script>。
- 每个片段用 `<div class="panel">...</div>` 包裹若干面板。

## 二、可用的 HTML 组件（务必只用这些）

结构：
- `<div class="panel">` 白色卡片面板，每页用 2~4 个
- `<h2 class="sec">标题</h2>` 面板内主标题（带蓝色左边框）
- `<h3 class="sub">小标题</h3>` 小节标题
- `<p>文本</p>`、`<strong>加粗</strong>`、`<code>行内代码</code>`
- `<ul><li>...</li></ul>`、`<ol class="bullets"><li>...</li></ol>`

提示框：
- `<div class="def"><div class="label">定义</div>内容</div>` 定义框
- `<div class="note"><span class="label">提示</span>内容</div>` 蓝色提示
- `<div class="warn"><span class="label">注意</span>内容</div>` 黄色警告
- `<div class="trap"><span class="label">易错点</span>内容</div>` 红色易错
- `<div class="ok"><span class="label">要点</span>内容</div>` 绿色要点

卡片网格（并列展示概念）：
```
<div class="grid">
  <div class="card"><h5>标题 <span class="tag">标签</span></h5><p>说明</p></div>
  ...
</div>
```
标签 class 可选：`tag`（蓝）、`tag g`（绿）、`tag r`（红）

表格：
```
<div class="table-wrap"><table>
<thead><tr><th>列1</th><th>列2</th></tr></thead>
<tbody><tr><td><strong>行1</strong></td><td>说明</td></tr></tbody>
</table></div>
```

步骤条：
```
<ol class="steps"><li>步骤一...</li><li>步骤二...</li></ol>
```

代码块（伪代码 / 命令 / 系统调用）：
```
<pre><code>第一行
<span class="cm">这是注释</span>
<span class="kw">关键字</span>
<span class="st">字符串</span></code></pre>
```
注意：HTML 里的 < > & 必须写成 &lt; &gt; &amp;

图片（必须自己用内联 SVG 绘制，禁止外链图片）：
```
<figure>
<svg viewBox="0 0 860 260" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="图示说明">
  <rect width="860" height="260" fill="#fff"/>
  ... 绘制内容 ...
</svg>
<figcaption>图注说明</figcaption>
</figure>
```
SVG 配色参考：底色 #fff；主蓝 #1F5C99 / 深蓝 #16467A / 浅蓝 #E8F1F9；红 #C25450 / #FBEFEF；绿 #3E8E5A / #ECF5EE；黄 #E8A33D / #FFF6E9；文字 #1B2430 / #4A5568 / #7A8699；边框 #E2E7EE。字体用默认即可，字号 12~15。箭头用 `<marker>` 定义。每个详解页至少 1 张 SVG 图，复杂知识点可 2~3 张。图要真正表达该知识点（流程、结构、状态转换、对比等），不要占位图。

## 三、两类页面的内容侧重

### 详解页（detail）
面向理解原理，图文并茂、文字精简。结构建议：
1. 面板1：核心概念一图解构（放 1~2 张 SVG 图 + 精简要点 + def 定义框）
2. 面板2：机制/过程拆解（steps 步骤条 或 grid 卡片 或 SVG 流程图 + 关键 note/warn）
3. 面板3：易错点/对比/小结（table 对比表 + trap/ok 框）
要求：文字尽量少而精炼，多用图；保证知识准确、更新（可提现代系统的机制）。

### 实现页（shixian）
对应真实操作系统（Linux / Windows / 鸿蒙等）里的实际落地。开头必须放 osbar：
```
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
</div>
```
（按该知识点实际相关的系统选用，不必三个都放。）
然后用 `<h3 class="sub">系统 · 机制</h3>` 分系统讲解，每个系统配：
- 1~2 段真实机制说明（准确描述该系统如何实现该知识点对应的原理）
- 1 段真实代码/命令/API/内核结构体（<pre><code>），必须真实存在
- 结尾可用 note/trap 做对照或易错提示
要求：Linux 可用内核源码函数名（如 __schedule、do_fork、handle_mm_fault、ext4、CFS、futex、slab 等）和 bash 命令；Windows 可用 Win32 API / 内核对象（如 CreateProcess、CRITICAL_SECTION、Working Set、NTFS）；鸿蒙可用 LiteOS / OpenHarmony 的机制（如 LOS_* 系列、HDF 驱动框架、方舟文件系统）。不确定的名称不要写。

## 四、质量自检
写完后逐条检查：
- BODIES 的 key 是否与你负责的知识点 id 完全一致
- 字符串用 Python 原始字符串 r"""..."""，内部不要出现连续三个双引号
- HTML 标签是否闭合
- SVG 是否用 viewBox 且能表达知识点
- 命令/API/函数名是否真实准确
