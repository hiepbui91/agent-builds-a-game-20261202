#!/usr/bin/env python3
"""Composite the make.fun 16:9 referral end card over the last 2.5s of the
rendered frames (video frames 345..419, t=11.5..14.0s), per the press pack:
- blur the clip ~28px and turn saturation down, easing in over ~0.8s;
- lay the press pack's transparent card over it, as fetched, unaltered;
- once the field comes to rest (card time 1.433s), type our own referral
  code into the field in JetBrains Mono Bold 62px, ink #191419, covering
  the blinking caret with white first.
"""
import os
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

FRAMES = "/tmp/ss-frames"
CARD = "/tmp/ss-card"
REFERRAL_CODE = "thadae9j"
FONT = "/home/hatch/workspace/makefun/post-x-the-agent-builds-a-game-from-20261202-0800/JetBrainsMono-Bold.ttf"

START_FRAME = 345          # 11.5s into a 14s, 30fps video
N = 75                     # 2.5s * 30fps
REST_FRAME = 43            # card rest_s 1.433 * 30fps
CODE_X, CODE_CENTRE_Y = 432, 733
CODE_SIZE = 62
CARET = (430, 692, 439, 773)  # cover the blinking caret with white


def main():
    code_font = ImageFont.truetype(FONT, CODE_SIZE)
    for k in range(N):
        f = START_FRAME + k
        base = Image.open(os.path.join(FRAMES, "frame_%04d.png" % f)).convert("RGB")
        # Ease blur 0 -> 28px and saturation 1 -> 0.35 over the first 0.8s.
        ease = min(1.0, k / 24.0)
        if ease > 0:
            base = base.filter(ImageFilter.GaussianBlur(radius=28 * ease))
            base = ImageEnhance.Color(base).enhance(1 - 0.65 * ease)
        card = Image.open(os.path.join(CARD, "card_%03d.png" % (k + 1))).convert("RGBA")
        base.paste(card, (0, 0), card)
        if k >= REST_FRAME:
            d = ImageDraw.Draw(base)
            d.rectangle(CARET, fill=(255, 255, 255))
            d.text((CODE_X, CODE_CENTRE_Y), REFERRAL_CODE, font=code_font,
                   fill=(25, 20, 25), anchor="lm")
        base.save(os.path.join(FRAMES, "frame_%04d.png" % f))
    print("end card composited onto frames %d..%d" % (START_FRAME, START_FRAME + N - 1))


if __name__ == "__main__":
    main()
