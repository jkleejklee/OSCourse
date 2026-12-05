# 真实系统实现页 · 改造规范（新）

## 目标
基于现有 `parts/shixian_*.py` 的内容，改造为新的统一格式。

## 新格式要求

### 1. OS 标签条（保留）
```
<div class="osbar">
  <span class="os-linux">Linux</span>
  <span class="os-win">Windows</span>
  <span class="os-harmony">HarmonyOS</span>
  <span class="os-android">Android</span>
  <span class="os-mac">macOS</span>
</div>
```
5 个标签全部保留。

### 2. 每个系统一个小节，用 `<h3 class="sub">系统名 · 主题</h3>` 开头

### 3. 各系统的内容形式（严格遵守）

**Linux**：文字说明 + bash 命令（`<pre><code>` 里只放命令，不放 C 语言源码）。命令必须真实存在。
例如：`cat /proc/self/status`、`ps -ef`、`getconf PAGESIZE`、`vmstat 1`、`strace -e trace=...` 等。

**Windows**：只用 cmd 命令（`<pre><code>` 里只放 cmd 命令，如 `tasklist`、`systeminfo`、`wmic`、PowerShell 的 `Get-Process` 等），不要任何 C/Win32 源代码。命令必须真实存在。文字说明可描述机制（如工作集、优先级），但代码块里只有命令。

**HarmonyOS（鸿蒙）**：只要文字说明，不要任何代码块。描述机制原理即可。

**Android**：只要文字说明，不要代码块。描述该知识点在 Android（基于 Linux 内核 + ART 虚拟机）里的对应机制。

**macOS**：只要文字说明，不要代码块。描述该知识点在 macOS/XNU 内核里的对应机制。

### 4. 内容准确性
- 命令必须真实存在、语法正确
- 机制描述必须准确，不确定的不要写
- 全部中文，术语可带英文缩写

### 5. HTML 组件
沿用原规范 class：panel / sec / sub / osbar / grid / card / note / warn / trap / ok / pre > code（cm 注释）/ table-wrap / tag
- 代码块里 `< > &` 必须转义为 `&lt; &gt; &amp;`
- 每个系统小节末尾可用 note/trap 补充

### 6. 输出格式
Python 模块：`BODIES = {}`，`BODIES["chX-Y"] = r"""..."""`

## 重要
- 保留原文件里 Linux 部分的机制文字说明和命令（把 C 源码替换为等价的 bash 命令）
- Windows 把源码删掉，换成 cmd 命令
- 鸿蒙删掉所有代码块，只留文字
- 新增 Android、macOS 两个纯文字小节
