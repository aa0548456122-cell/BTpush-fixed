#!/usr/bin/env python3
from PIL import Image, ImageDraw
from pathlib import Path
import math

out = Path("android/res/drawable-xxxhdpi")
out.mkdir(parents=True, exist_ok=True)

def draw(size, mono=False):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if not mono:
        pix = im.load()
        radius = int(size * .24)
        for y in range(size):
            for x in range(size):
                if (x-radius)**2+(y-radius)**2 <= (size-radius)**2 and x >= 0 and y >= 0:
                    t = (x+y)/(2*size)
                    pix[x,y] = (int(255-35*t), int(176-82*t), int(138+4*t), 255)
        # Rounded-square mask
        mask = Image.new("L",(size,size),0)
        md = ImageDraw.Draw(mask)
        md.rounded_rectangle((0,0,size-1,size-1), radius=int(size*.24), fill=255)
        im.putalpha(mask)
        d = ImageDraw.Draw(im)
    else:
        d = ImageDraw.Draw(im)
    s = size
    white = (255,255,255,255)
    # Simple bell silhouette centered in the icon.
    d.ellipse((.445*s,.16*s,.555*s,.27*s), fill=white)
    d.polygon([
        (.50*s,.22*s),(.39*s,.25*s),(.32*s,.34*s),(.30*s,.48*s),
        (.28*s,.65*s),(.22*s,.73*s),(.78*s,.73*s),(.72*s,.65*s),
        (.70*s,.48*s),(.68*s,.34*s),(.61*s,.25*s)
    ], fill=white)
    d.rounded_rectangle((.42*s,.73*s,.58*s,.84*s), radius=max(1,int(.06*s)), fill=white)
    return im

draw(192).save(out/"icon.png")
draw(96, True).save(out/"ic_stat.png")
