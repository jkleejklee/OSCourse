# -*- coding: utf-8 -*-
"""生成课程主页 index.html（内容取自 src/第1章 操作系统引论-1.pptx）。"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import data_campus  # noqa: E402

WEB = "https://jkleejklee.github.io/OSCourse/"
GIT = "https://github.com/jkleejklee/OSCourse"

HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>408 操作系统 · 课程主页</title>
<link rel="stylesheet" href="assets/common.css">
<link rel="stylesheet" href="assets/home.css">
</head>
<body>
<header class="hero">
  <div class="hero-bg" id="heroBg" data-base="./" style="background-image:url('./media/campus/campus-01.jpg')"></div>
  <div class="hero-inner">
    <span class="eyebrow">吉林师范大学 · 操作系统课程</span>
    <h1>操作系统课程</h1>
    <p class="lead">计算机卓越班2025级 · 2026-2027（二）</p>
    <a class="home-cta" href="topics/ch1-1/index.html">进入课程 →</a>
  </div>
</header>
<main class="home">
  <section class="home-sec">
    <h2 class="sec">教学计划</h2>
    <div class="info-grid">
      <div class="info-card"><span class="k">课程性质</span><strong>专业必修课，4 学分</strong></div>
      <div class="info-card"><span class="k">学时安排</span><strong>理论教学，4 学时 × 18 周</strong></div>
      <div class="info-card"><span class="k">学习方式</span><strong>慕课自学（视频 + 教材 + PPT）<br>课堂学习（讲解 + 答疑）</strong></div>
      <div class="info-card"><span class="k">课程支持</span>
        <strong>课程网页：</strong><a href="https://jkleejklee.github.io/OSCourse/" target="_blank" rel="noopener">jkleejklee.github.io/OSCourse</a><br>
        <strong>源文件：</strong><a href="https://github.com/jkleejklee/OSCourse" target="_blank" rel="noopener">github.com/jkleejklee/OSCourse</a>
      </div>
    </div>
  </section>

  <section class="home-sec">
    <h2 class="sec">教材</h2>
    <div class="book-grid">
      <div class="book-card book-with-cover">
        <img class="book-cover" src="media/book/cover-textbook-muke.png" alt="《计算机操作系统（慕课版）》第二版封面">
        <div class="book-text">
          <h3>《计算机操作系统（慕课版）》第二版</h3>
          <p>Bilibili 课程视频：<a href="https://www.bilibili.com/video/BV17h411B7yW/" target="_blank" rel="noopener">BV17h411B7yW</a></p>
          <p>课程主页：<a href="https://www.rymooc.com/course/show/1218" target="_blank" rel="noopener">rymooc.com/course/show/1218</a></p>
        </div>
      </div>
      <div class="side-book">
        <img src="media/book/cover-exercise-analysis.jpg" alt="习题解析手册封面">
        <span>习题解析手册</span>
      </div>
      <div class="side-book">
        <img src="media/book/cover-lab-guide.jpg" alt="实验指导手册封面">
        <span>实验指导手册</span>
      </div>
    </div>
  </section>

  <section class="home-sec">
    <h2 class="sec">参考书</h2>
    <div class="ref-grid">
      <div class="book-card book-with-cover">
        <img class="book-cover" src="media/book/cover-os-principle-impl.jpg" alt="《操作系统：原理与实现》封面">
        <div class="book-text">
          <h3>《操作系统：原理与实现》</h3>
          <p class="meta">作者：陈海波 · 学校：上海交通大学 · 出版：机械工业出版社</p>
          <ul>
            <li><a href="https://www.bilibili.com/video/BV1B341117Ez/" target="_blank" rel="noopener">Bilibili 课程视频（2021）</a></li>
            <li><a href="https://www.bilibili.com/video/BV1ki4y1m7h7/" target="_blank" rel="noopener">Bilibili 课程视频（2022）</a></li>
          </ul>
        </div>
      </div>
      <div class="book-card book-with-cover">
        <img class="book-cover" src="media/book/cover-ostep-cn.jpg" alt="《操作系统导论》（OSTEP 中译本）封面">
        <div class="book-text">
          <h3>《Operating Systems: Three Easy Pieces》</h3>
          <p>网站：<a href="https://pages.cs.wisc.edu/~remzi/OSTEP/" target="_blank" rel="noopener">pages.cs.wisc.edu/~remzi/OSTEP/</a></p>
          <p class="meta">《操作系统导论》翻译：王海鹏 · 出版：人民邮电出版社</p>
        </div>
      </div>
    </div>
  </section>

  <section class="home-sec">
    <h2 class="sec">其他参考</h2>
    <div class="ref-grid">
      <div class="book-card">
        <h3>《图解系统》</h3>
        <p class="meta">作者：小林</p>
        <p>网址：<a href="https://xiaolincoding.com/os/" target="_blank" rel="noopener">xiaolincoding.com/os/</a></p>
      </div>
      <div class="book-card">
        <h3>《操作系统：设计与实现》</h3>
        <p class="meta">主讲：蒋炎岩 · 学校：南京大学</p>
        <ul>
          <li><a href="https://www.bilibili.com/video/BV1opAfzpEf9" target="_blank" rel="noopener">Bilibili 课程视频</a></li>
          <li><a href="https://jyywiki.cn/OS/2026/" target="_blank" rel="noopener">课程主页：jyywiki.cn/OS/2026/</a></li>
        </ul>
      </div>
      <div class="book-card">
        <h3>CS-Notes</h3>
        <p class="meta">作者：CyC · 开源笔记</p>
        <p>主页：<a href="https://cyc2018.xyz/" target="_blank" rel="noopener">cyc2018.xyz</a></p>
        <p>操作系统：<a href="https://cyc2018.xyz/#/notes/%E8%AE%A1%E7%AE%97%E6%9C%BA%E6%93%8D%E4%BD%9C%E7%B3%BB%E7%BB%9F%20-%20%E7%9B%AE%E5%BD%95" target="_blank" rel="noopener">计算机操作系统 - 目录</a></p>
      </div>
    </div>
  </section>
</main>
<footer>408 统考 · 操作系统 · 课程主页</footer>
<script>window.CAMPUS_IMAGES=__IMGS__;</script>
<script src="assets/hero-bg.js" defer></script>
</body>
</html>
"""

imgs = json.dumps(data_campus.IMAGES, ensure_ascii=False, separators=(",", ":"))
out = HTML.replace("__IMGS__", imgs)
io.open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)
print("written index.html", len(out))
