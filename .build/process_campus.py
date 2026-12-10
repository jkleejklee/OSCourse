# -*- coding: utf-8 -*-
"""从微信文章下载的图片中裁掉后期水印、拆分拼接图、统一输出尺寸。

输出：media/campus/campus-01.jpg ... 与 .build/data_campus.py
所有输出均为 640x360（16:9），按居中裁剪获得，绝不拉伸。
"""
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.environ.get("CAMPUS_SRC", "C:/tmp/wx_images")
OUT = os.path.join(ROOT, "media", "campus")
DATA = os.path.join(ROOT, ".build", "data_campus.py")

# 文章去重后使用的原图编号：
# 01/43/44 是同一张方形拼图，取分辨率更高的 03；偶数编号是与奇数编号几乎相同的重复图。
SOURCES = [3, 5, 7, 9, 11, 13, 15, 17, 19,
           21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41]

GRID_2X2 = {3, 15}
GRID_1X3 = {5, 7, 9, 11, 13, 17, 19}
PORTRAIT_SINGLE = {29}

TARGET_W, TARGET_H = 640, 360


def center_crop_16_9(im):
    """按比例居中裁成 16:9，不拉伸。"""
    w, h = im.size
    target_ratio = TARGET_W / TARGET_H
    ratio = w / h
    if ratio > target_ratio:
        nw = int(round(h * target_ratio))
        x = (w - nw) // 2
        return im.crop((x, 0, x + nw, h))
    if ratio < target_ratio:
        nh = int(round(w / target_ratio))
        y = (h - nh) // 2
        return im.crop((0, y, w, y + nh))
    return im


def boxes_for(n, im):
    """返回去水印、拆分后的子图裁剪框。"""
    w, h = im.size
    if n in GRID_2X2:
        # 上下各裁掉水印带（约中心上下各 45~60px），左右接缝各留 2px。
        x, y = w // 2, h // 2
        top_end = y - 48
        bot_start = y + 58
        return [(0, 0, x - 2, top_end),
                (x + 2, 0, w, top_end),
                (0, bot_start, x - 2, h),
                (x + 2, bot_start, w, h)]
    if n in GRID_1X3:
        # 三幅竖排；水印集中在第二条接缝 y=2h/3 上下约 100px。
        y1, y2 = h // 3, 2 * h // 3
        return [(0, 0, w, y1 - 4),
                (0, y1 + 4, w, y2 - 100),
                (0, y2 + 105, w, h)]
    if n in PORTRAIT_SINGLE:
        return [(0, 0, w, 1780)]
    # 1920x1280 横幅单图：水印在底部约 y>=1170。
    return [(0, 0, w, 1170)]


def main():
    os.makedirs(OUT, exist_ok=True)
    names = []
    idx = 0
    for n in SOURCES:
        path = os.path.join(SRC, "%02d.jpg" % n)
        if not os.path.exists(path):
            raise SystemExit("missing source image: " + path)
        im = Image.open(path).convert("RGB")
        for box in boxes_for(n, im):
            piece = im.crop(box)
            if piece.width < 80 or piece.height < 80:
                continue
            piece = center_crop_16_9(piece).resize((TARGET_W, TARGET_H), Image.LANCZOS)
            idx += 1
            name = "campus-%02d.jpg" % idx
            piece.save(os.path.join(OUT, name), "JPEG", quality=88, optimize=True, progressive=True)
            names.append(name)
            print("%02d -> %s  box=%s" % (n, name, box))

    with open(DATA, "w", encoding="utf-8") as f:
        f.write("# -*- coding: utf-8 -*-\n")
        f.write('"""页头右上角校园背景图清单（由 process_campus.py 生成）。"""\n')
        f.write("IMAGES = [\n")
        for name in names:
            f.write('    "media/campus/%s",\n' % name)
        f.write("]\n")
    print("generated %d images -> %s" % (len(names), OUT))


if __name__ == "__main__":
    main()
