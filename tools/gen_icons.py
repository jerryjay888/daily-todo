#!/usr/bin/env python3
"""데일리 할 일 앱 아이콘 생성 (인디고→퍼플 그라데이션 + 흰색 달력·체크)."""
from PIL import Image, ImageDraw

S = 2048  # 4x supersampling of 512


def gradient(size):
    # 대각선 그라데이션: 좌상 #5b5bd6 → 우하 #8b5cf6
    base = Image.new("RGB", (2, 2))
    base.putpixel((0, 0), (91, 91, 214))
    base.putpixel((1, 0), (108, 87, 228))
    base.putpixel((0, 1), (112, 85, 226))
    base.putpixel((1, 1), (139, 92, 246))
    return base.resize((size, size), Image.BICUBIC).convert("RGBA")


def soft_glow(size):
    # 좌상단 은은한 하이라이트
    layer = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(layer)
    steps = 90
    cx, cy = size * 0.30, size * 0.20
    rmax = size * 0.72
    for i in range(steps, 0, -1):
        r = rmax * i / steps
        a = int(46 * (1 - i / steps) ** 1.4)
        d.ellipse([cx - r, cy - r * 0.85, cx + r, cy + r * 0.85], fill=a)
    white = Image.new("RGBA", (size, size), (255, 255, 255, 0))
    white.putalpha(layer)
    return white


def draw_symbol(size):
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    u = size / 512.0

    def sc(v):
        return v * u

    W = int(sc(23))          # 선 굵기
    white = (255, 255, 255, 255)

    # 달력 몸통 (둥근 사각 테두리)
    d.rounded_rectangle(
        [sc(104), sc(150), sc(408), sc(410)],
        radius=sc(50), outline=white, width=W,
    )
    # 머리 구분선
    d.line([sc(104), sc(226), sc(408), sc(226)], fill=white, width=W)
    # 고리 두 개
    d.rounded_rectangle([sc(168), sc(104), sc(168) + W, sc(178)], radius=W // 2, fill=white)
    d.rounded_rectangle([sc(344) - W, sc(104), sc(344), sc(178)], radius=W // 2, fill=white)

    # 체크
    d.line(
        [(sc(168), sc(300)), (sc(228), sc(360)), (sc(348), sc(252))],
        fill=white, width=int(sc(34)), joint="curve",
    )
    r = sc(17)
    for pt in [(sc(168), sc(300)), (sc(348), sc(252))]:
        d.ellipse([pt[0] - r, pt[1] - r, pt[0] + r, pt[1] + r], fill=white)
    return layer


def build():
    img = gradient(S)
    img = Image.alpha_composite(img, soft_glow(S))
    img = Image.alpha_composite(img, draw_symbol(S))
    return img


def main():
    art = build()
    for name, px in [
        ("icon-512.png", 512),
        ("icon-192.png", 192),
        ("apple-touch-icon.png", 180),
    ]:
        art.resize((px, px), Image.LANCZOS).save(name, "PNG", optimize=True)
        print("saved", name, px)


if __name__ == "__main__":
    main()
