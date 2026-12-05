# 操作系统课程网页

吉林师范大学《操作系统》课程站点，包含 16 个知识点页面及配套可视化、发展史图库和操作系统演化谱系。

## 打开方式

直接用浏览器打开 `index.html` 课程首页，或打开 `topics/<章节>/index.html`（如 `topics/ch1-2/index.html`）。站点全部为静态文件，无需服务器或联网。

## 目录结构

```
.
├── index.html              课程首页
├── topics/                 16 个知识点页面（ch1-1 ~ ch5-3）
├── assets/                 样式与脚本（CSS、可视化 JS）
├── media/                  ★ 全部运行所需图片与视频，统一存放
│   ├── book/               教材正文配图（161 张）
│   ├── history/            计算史图库，按发展阶段分 6 个子目录（186 张）
│   ├── evo/                操作系统演化图的截图与 logo（113 个）
│   └── video/              演化图/正文视频与悬停图（6 个文件）
└── .build/                 构建与校验脚本
```

页面内的媒体引用统一为 `../../media/...`；新增资源请放进 `media/` 对应子目录。

## 重新生成与校验

```bash
python .build/gen.py            # 重新生成全部知识点页
python .build/check_pages.py    # 全站结构与资源校验
```

校验覆盖标签结构、面板、参考资料、DOM id、JS 语法，以及所有图片、视频、logo 的路径。


## 素材来源

界面截图主要来自 [toastytech 的 GUI 档案](http://toastytech.com/guis/index.html)，计算史图片来自 Wikimedia Commons，教材配图来自课程资料，部分徽标来自 Simple Icons。相关素材版权归原作者所有，仅用于课程教学。
