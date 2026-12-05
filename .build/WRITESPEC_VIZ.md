# 可视化演示页制作规范（必读）

你要为 408 操作系统网站制作【交互式可视化演示页】。参照已完成的 ch2-2 进程调度页（这是质量基准）。

## 一、参考样板（务必先读）

- 页面结构：`I:/Local/OSCourse/.build/data_viz.py`（ch2-2 的 HTML 数据片段）
- 交互脚本：`I:/Local/OSCourse/assets/viz_ch2-2.js`（ch2-2 的完整 JS 模拟器）
- 公共样式：`I:/Local/OSCourse/assets/viz.css`（已定义通用 class，**不要修改此文件**）

## 二、你要产出的文件（每个知识点 2 样）

1. **数据分片**：`I:/Local/OSCourse/.build/parts/viz_<批次>.py`
   ```python
   # -*- coding: utf-8 -*-
   BODIES = {}
   BODIES["chX-Y"] = r"""<HTML片段>"""
   ```
   一个分片文件可含你负责的多个知识点。

2. **独立 JS**：`I:/Local/OSCourse/assets/viz_<知识点id>.js`
   例如 ch3-2 → `viz_ch3-2.js`。每个知识点一个独立 JS 文件（IIFE 封装）。

## 三、页面 HTML 结构要求

外层必须是 `<div class="panel viz-panel">`，内部依次：

1. `<h2 class="sec">XXX · 交互式动画演示</h2>`
2. `<p class="viz-intro">一段中文说明：这个知识点讲什么、动画演示什么、能观察到什么。</p>`
3. **控制/输入区**：算法或参数选择按钮、输入参数（可用 `viz-toolbar` / `algo-tabs` / `viz-inputs` 等公共 class）
4. **舞台区**：动画核心区域（队列、内存块、状态图等），自己设计结构
5. **播放控制条**：必须包含重置/上一步/播放/下一步/速度这类控制（可复用 `viz-controls` 的 class 和结构），要有步骤编号和状态说明文本
6. **统计/结果区**：随步骤更新的数据表格或指标（复用 `viz-stats`、`viz-table`）
7. **对照/说明区**：多算法对比或原理要点（可选，复用 `compare-area`）

公共 class（来自 viz.css，直接用）：
`viz-panel, viz-intro, viz-toolbar, algo-tabs, algo-tab, quantum-ctrl, viz-inputs, viz-inputs-head, proc-inputs, proc-cards, viz-note, viz-stage, stage-head, policy-name, clock, stage-grid, stage-col, col-title, ready-queue, cpu-box, gantt-area, gantt, gseg, viz-controls, step-info, ctrl-btn, speed-ctrl, speed-btn, time-info, viz-stats, stats-title, step-desc, viz-table, compare-area, compare-note, cn, code-area`

**专用样式**：你页面特有的元素样式，写在你自己数据片段开头的 `<style>...</style>` 里（页面私有，不要改 viz.css）。配色用：主蓝 #1F5C99 / #5B8FF9，绿 #5AD8A6 / #3E8E5A，黄 #F6BD16，紫 #9270CA，红 #C25450，浅底 #F6F7F9，边框 #E2E7EE，文字 #1B2430 / #4A5568。

## 四、JS 交互要求（关键）

每个 JS 必须是**真正可交互的动画**，不是静态图。结构范本：

```js
(function(){
  var root=document.querySelector('.viz-panel'); if(!root)return;
  var $=function(id){return document.getElementById(id);};
  var steps=[],idx=0,timer=null,speed=1;

  // 1) 模拟函数：根据参数生成步骤快照数组
  function simulate(params){
    var snaps=[];
    // ... 按算法逐步推进，每步 push 一个快照对象
    // 快照里包含该时刻所有要渲染的状态数据
    return snaps;
  }
  // 2) 渲染函数：把 steps[idx] 渲染到 DOM
  function render(){ var s=steps[idx]; /* 更新各部分 DOM */ }
  // 3) 播放控制：播放/暂停/上一步/下一步/重置/速度/参数切换
  // ...
  rebuild();
})();
```

必须做到：
- 有模拟算法，逐步推进生成快照（不是一次性显示结果）
- 每步渲染出状态变化（位置移动、颜色变化、数值更新、指针移动等）
- 播放/暂停/单步/重置/速度都可用
- 参数/算法切换后重新模拟并从头播放
- 统计表随步骤更新
- 无外部依赖、无网络请求

## 五、内容准确性

- 算法逻辑必须正确，数值必须准确（与经典教材一致）
- 全中文；术语可带英文缩写
- 不写"资料来源""参考某某"之类说明文字
- 数据片段的字符串用 Python 原始字符串 r"""..."""，内部不要出现连续三个双引号
- HTML 标签闭合；代码块里的 `< > &` 转义为 `&lt; &gt; &amp;`

## 六、自检

写完后检查：
- BODIES 的 key 与你负责的知识点 id 完全一致
- 每个知识点都有对应的 viz_<id>.js 文件
- JS 里 querySelector('.viz-panel') 能匹配到你的 HTML
- 所有 getElementById 的 id 在你的 HTML 里都存在（这是最容易出错的地方！逐个核对）
- JS 语法正确（可用 node --check 验证）
