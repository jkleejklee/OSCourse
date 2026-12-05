# -*- coding: utf-8 -*-
"""解析小林coding epub：按 h3 主题切段，按知识点归类，图片本地化，生成 data_extend.py。"""
import os, re, io, shutil, glob

BUILD = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BUILD, "epub_extract", "EPUB")
IMG_SRC = os.path.join(SRC, "media")
WEB_IMG = os.path.join(os.path.dirname(BUILD), "media", "book")
os.makedirs(WEB_IMG, exist_ok=True)

# 知识点 -> [(文件, h3标题), ...]  精选最贴合考点的主题段落
MAP = {
 "ch1-1": [("ch002.xhtml","图灵机的工作方式"),("ch002.xhtml","冯诺依曼模型"),("ch003.xhtml","内核")],
 "ch1-2": [("ch003.xhtml","Linux 的设计"),("ch003.xhtml","Windows 设计")],
 "ch1-3": [("ch002.xhtml","程序执行的基本过程"),("ch002.xhtml","中断是什么？"),("ch002.xhtml","CPU 如何读写数据的？")],
 "ch1-4": [("ch003.xhtml","内核"),("ch003.xhtml","Linux 的设计"),("ch003.xhtml","Windows 设计")],
 "ch2-1": [("ch005.xhtml","进程"),("ch005.xhtml","线程")],
 "ch2-2": [("ch006.xhtml","进程调度算法"),("ch005.xhtml","调度")],
 "ch2-3": [("ch005.xhtml","竞争与协作"),("ch005.xhtml","互斥与同步的实现和使用"),("ch005.xhtml","经典同步问题")],
 "ch2-4": [("ch005.xhtml","死锁的概念"),("ch005.xhtml","避免死锁问题的发生"),("ch005.xhtml","利用工具排查死锁问题")],
 "ch3-1": [("ch004.xhtml","内存分段"),("ch004.xhtml","内存分页"),("ch004.xhtml","段页式内存管理")],
 "ch3-2": [("ch004.xhtml","虚拟内存"),("ch004.xhtml","Linux 内存管理"),("ch006.xhtml","内存页面置换算法")],
 "ch4-1": [("ch007.xhtml","文件系统的基本组成"),("ch007.xhtml","文件的存储"),("ch007.xhtml","文件的使用")],
 "ch4-2": [("ch007.xhtml","目录的存储"),("ch007.xhtml","软链接和硬链接")],
 "ch4-3": [("ch007.xhtml","虚拟文件系统"),("ch007.xhtml","文件系统的结构"),("ch007.xhtml","空闲空间管理")],
 "ch5-1": [("ch008.xhtml","设备控制器"),("ch008.xhtml","I/O 控制方式"),("ch008.xhtml","存储系统 I/O 软件分层")],
 "ch5-2": [("ch008.xhtml","设备驱动程序"),("ch008.xhtml","通用块层"),("ch009.xhtml","为什么要有 DMA 技术?")],
 "ch5-3": [("ch006.xhtml","磁盘调度算法"),("ch006.xhtml","扫描算法"),("ch007.xhtml","空闲空间管理")],
}

def esc(s):
    return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

def clean_html(seg):
    """清洗 epub 的 xhtml 片段为网站可接受的 HTML：保留 p/h4/图/表格/代码，去样式类。"""
    s = seg
    # 图片路径改为本地
    def img_repl(m):
        tag = m.group(0)
        src = re.search(r'src="([^"]+)"', tag)
        if not src: return tag
        fname = os.path.basename(src.group(1))
        return '<img src="../../media/book/%s" alt="示意图" loading="lazy">' % fname
    s = re.sub(r'<img\b[^>]*>', img_repl, s)
    # h3->h4（网站用panel内h4），h4->h5
    s = re.sub(r'</?h3[^>]*>', lambda m: '<h4 class="sub-title">' if not m.group(0).startswith('</') else '</h4>', s)
    # 去掉注释、script、style
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    s = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', '', s, flags=re.S)
    # 去掉外部超链接，只保留链接文字（内容完全本地化）
    s = re.sub(r'<a\b[^>]*href="https?://[^"]*"[^>]*>(.*?)</a>', r'\1', s, flags=re.S)
    s = re.sub(r'<a\b[^>]*>(.*?)</a>', r'\1', s, flags=re.S)
    # 去掉所有 class/id 属性，保留 src/href/colspan 等
    def strip_attrs(m):
        tag = m.group(0)
        tag = re.sub(r'\s(class|id|style|width|height|align|border|cellpadding|cellspacing)="[^"]*"', '', tag)
        return tag
    s = re.sub(r'<\w+\b[^>]*>', strip_attrs, s)
    # 去掉 epub 的 section 包装（内容保留），去掉空 figcaption
    s = re.sub(r'</?section\b[^>]*>', '', s)
    s = re.sub(r'<figcaption[^>]*>\s*</figcaption>', '', s)
    s = re.sub(r'<figure>\s*</figure>', '', s)
    s = re.sub(r'<hr\s*/?>', '', s)
    # 去掉空引用块
    s = re.sub(r'<blockquote>\s*</blockquote>', '', s)
    # 空段落
    s = re.sub(r'<p>\s*</p>', '', s)
    return s.strip()

def split_h3(path):
    h = io.open(path, encoding='utf-8').read()
    parts = re.split(r'(<h3[^>]*>.*?</h3>)', h, flags=re.S)
    segs = {}
    cur = None; buf = []
    for p in parts:
        if re.match(r'<h3', p):
            if cur:
                t = re.sub(r'<[^>]+>', '', cur).strip()
                t = re.sub(r'\s+', ' ', t)
                segs[t] = ''.join(buf)
            cur = p; buf = []
        elif cur is not None:
            buf.append(p)
    if cur:
        t = re.sub(r'<[^>]+>', '', cur).strip(); segs[t]=''.join(buf)
    return segs

def main():
    # 收集需要复制的图片
    used_imgs = set()
    cache = {}
    for f in glob.glob(os.path.join(SRC,'text','*.xhtml')):
        cache[os.path.basename(f)] = split_h3(f)
    out = ["# -*- coding: utf-8 -*-\n", "BODIES = {}\n"]
    for tid, topics in MAP.items():
        panels = []
        for fn, title in topics:
            seg = cache.get(fn, {}).get(title)
            if not seg:
                # 尝试宽松匹配
                for k,v in cache.get(fn,{}).items():
                    if title.replace(' ','') in k.replace(' ',''):
                        seg = v; break
            if not seg:
                print("MISS", tid, fn, title); continue
            # 记录图片
            for m in re.findall(r'src="\.\./media/([^"]+)"', seg):
                used_imgs.add(m)
            cleaned = clean_html(seg)
            panels.append('<div class="panel ext-panel">\n<h4 class="sub-title">%s</h4>\n%s\n</div>' % (esc(title), cleaned))
        body = '\n'.join(panels)
        # 底部来源标记
        body += '\n<div class="ext-source">图文内容来自小林coding《图解系统》</div>'
        out.append('BODIES["%s"] = r"""%s"""\n' % (tid, body))
    # 复制图片
    copied = 0
    for fname in used_imgs:
        src = os.path.join(IMG_SRC, fname)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(WEB_IMG, fname)); copied += 1
        else:
            print("IMG MISS", fname)
    with io.open(os.path.join(BUILD,'data_extend.py'),'w',encoding='utf-8') as f:
        f.write('\n'.join(out))
    print("copied images:", copied)
    print("knowledge points:", len(MAP))

if __name__ == "__main__":
    main()
