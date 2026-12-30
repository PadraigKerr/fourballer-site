#!/usr/bin/env python3
"""Renders the link-preview image (assets/og.png) and the icons.

FourBaller#3652, spec approved by Bruce 30 Dec 2026 (c8231455066):
1200x630, background #1E6F3E, the crest trimmed to its edges and 330 high on
the left, "Fourballer" in Kaushan Script 150 px white on the right, a 50 px
gap between them, the pair centred both ways.

    python3 tools/render-og.py       (needs Pillow)

Inputs are the copies in email/ (byte-identical to app/assets/art/crest.png
and app/assets/fonts/KaushanScript-Regular.ttf in the app repo).
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GREEN = (0x1E, 0x6F, 0x3E, 255)
W, H, CREST_H, GAP, FONT_PX = 1200, 630, 330, 50, 150

crest = Image.open(os.path.join(ROOT, "email/crest.png")).convert("RGBA")
crest = crest.crop(crest.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox())
cw = round(crest.width * CREST_H / crest.height)
crest_big = crest.resize((cw, CREST_H), Image.LANCZOS)

font = ImageFont.truetype(os.path.join(ROOT, "email/KaushanScript-Regular.ttf"), FONT_PX)
l, t, r, b = font.getbbox("Fourballer", anchor="ls")  # ink box around the baseline
tw, th = r - l, b - t

x0 = round((W - (cw + GAP + tw)) / 2)
img = Image.new("RGBA", (W, H), GREEN)
img.alpha_composite(crest_big, (x0, round((H - CREST_H) / 2)))
ImageDraw.Draw(img).text(
    (x0 + cw + GAP - l, round((H - th) / 2) - t), "Fourballer",
    font=font, fill=(255, 255, 255, 255), anchor="ls")
img.convert("RGB").save(os.path.join(ROOT, "assets/og.png"), optimize=True)

# apple-touch-icon: crest on brand green, 180x180, no transparency (iOS
# would paint transparent areas black). Favicon: the crest, 32x32 and 48x48.
icon = Image.new("RGBA", (180, 180), GREEN)
c = crest.copy(); c.thumbnail((140, 140), Image.LANCZOS)
icon.alpha_composite(c, ((180 - c.width) // 2, (180 - c.height) // 2))
icon.convert("RGB").save(os.path.join(ROOT, "assets/apple-touch-icon.png"), optimize=True)
fav = Image.new("RGBA", (48, 48), (0, 0, 0, 0))
c = crest.copy(); c.thumbnail((48, 48), Image.LANCZOS)
fav.alpha_composite(c, ((48 - c.width) // 2, (48 - c.height) // 2))
fav.save(os.path.join(ROOT, "favicon.ico"), sizes=[(32, 32), (48, 48)])
