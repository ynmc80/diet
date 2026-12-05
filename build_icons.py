#!/usr/bin/env python3
"""다이어트 체크 앱 아이콘 생성 (PIL, 슈퍼샘플링).

디자인: 민트 그라데이션 바탕 + 흰 물방울 + 민트 체크.
"""
from PIL import Image, ImageDraw

TOP = (127, 211, 236)     # #7fd3ec
BOT = (47, 191, 140)      # #2fbf8c
CHECK = (15, 143, 102)    # #0f8f66

SS = 4  # supersample


def gradient(size):
    img = Image.new("RGB", (size, size), BOT)
    px = img.load()
    for y in range(size):
        t = y / (size - 1)
        r = round(TOP[0] + (BOT[0] - TOP[0]) * t)
        g = round(TOP[1] + (BOT[1] - TOP[1]) * t)
        b = round(TOP[2] + (BOT[2] - TOP[2]) * t)
        for x in range(size):
            px[x, y] = (r, g, b)
    return img


def rounded_mask(size, radius_ratio=0.225):
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).rounded_rectangle(
        [0, 0, size - 1, size - 1], radius=int(size * radius_ratio), fill=255)
    return m


def draw_icon(px_size, scale=1.0, rounded=False):
    size = px_size * SS
    img = gradient(size).convert("RGBA")

    def X(u):
        return size * (0.5 + (u - 0.5) * scale)

    def Y(v):
        return size * (0.53 + (v - 0.53) * scale)

    # 물방울 = 위 삼각형 + 아래 원의 합집합
    drop = Image.new("L", (size, size), 0)
    dd = ImageDraw.Draw(drop)
    dd.polygon([(X(0.5), Y(0.185)), (X(0.262), Y(0.655)), (X(0.738), Y(0.655))], fill=255)
    dd.ellipse([X(0.5 - 0.238), Y(0.625 - 0.238), X(0.5 + 0.238), Y(0.625 + 0.238)], fill=255)

    white = Image.new("RGBA", (size, size), (255, 255, 255, 255))
    img.paste(white, (0, 0), drop)

    # 체크 표시
    d = ImageDraw.Draw(img)
    lw = max(2, int(size * 0.075 * scale))
    pts = [((X(0.392)), Y(0.612)), (X(0.468), Y(0.688)), (X(0.624), Y(0.528))]
    d.line(pts, fill=CHECK, width=lw, joint="curve")
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - lw / 2, y - lw / 2, x + lw / 2, y + lw / 2], fill=CHECK)

    img = img.resize((px_size, px_size), Image.LANCZOS)
    if rounded:
        img.putalpha(rounded_mask(px_size))
    return img


if __name__ == "__main__":
    draw_icon(192, 1.0, rounded=True).save("icon-192.png")
    draw_icon(512, 1.0, rounded=True).save("icon-512.png")
    draw_icon(180, 1.0, rounded=False).convert("RGB").save("icon-180.png")
    draw_icon(512, 0.72, rounded=False).save("icon-maskable-512.png")
    print("icons written")
