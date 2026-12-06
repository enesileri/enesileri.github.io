"""Ham ekran görüntülerini (assets/_raw) NextApps mockup stiline çevirir (assets/apps).
Stil: uygulama renginden koyuya gradyan, iki satır başlık + alt başlık, cihaz çerçevesi.
Kullanım: py tools/make_mockups.py   (Pillow gerekir)"""
from PIL import Image, ImageDraw, ImageFont
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'assets', '_raw')
OUT = os.path.join(ROOT, 'assets', 'apps')
FONTS = os.path.join(ROOT, 'tools', 'fonts')
W, H = 520, 1040

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mockup_spec import SPEC  # noqa: E402

def hexrgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))

def gradient(rgb):
    top = tuple(int(c*0.62) for c in rgb); bot = (11, 8, 22)
    img = Image.new('RGB', (W, H)); px = img.load()
    for y in range(H):
        t = min(1, y / (H*0.72)); t = t*t*(3-2*t)
        row = tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(3))
        for x in range(W): px[x, y] = row
    return img

def make(slug, n):
    rgb = hexrgb(SPEC[slug][0]); lines, sub = SPEC[slug][1][n-1]
    base = gradient(rgb); d = ImageDraw.Draw(base)
    ft = ImageFont.truetype(os.path.join(FONTS, 'Unbounded-Bold.ttf'), 38)
    fs = ImageFont.truetype(os.path.join(FONTS, 'Manrope-Medium.ttf'), 21)
    y = 44
    for ln in lines:
        w = d.textlength(ln, font=ft); d.text(((W-w)/2, y), ln, font=ft, fill='white'); y += 46
    w = d.textlength(sub, font=fs); d.text(((W-w)/2, y+14), sub, font=fs, fill=(225, 222, 240))
    raw = Image.open(os.path.join(RAW, f'{slug}-{n}.webp')).convert('RGB')
    pw = 436; ph = int(raw.height * pw / raw.width)  # ekran genişliği
    scr = raw.resize((pw, ph), Image.LANCZOS)
    top = 214; bez = 10; x0 = (W - pw)//2
    phone = Image.new('RGBA', (pw+2*bez, H-top+60), (0,0,0,0)); pd = ImageDraw.Draw(phone)
    pd.rounded_rectangle((0,0,pw+2*bez-1,H-top+120), radius=52, fill=(10,8,20,255), outline=(255,255,255,46), width=2)
    mask = Image.new('L', (pw, H-top+60), 0); md = ImageDraw.Draw(mask)
    md.rounded_rectangle((0,0,pw-1,H-top+120), radius=42, fill=255)
    inner = Image.new('RGBA', (pw, H-top+60), (0,0,0,0)); inner.paste(scr.crop((0,0,pw,min(ph,H-top+60))).convert('RGBA'), (0,0))
    phone.paste(inner, (bez, bez), mask)
    base.paste(phone, (x0-bez, top), phone)
    base.save(os.path.join(OUT, f'{slug}-{n}.webp'), 'WEBP', quality=88, method=6)

if __name__ == '__main__':
    only = sys.argv[1:] or list(SPEC)
    for s in only:
        for n in (1, 2, 3, 4): make(s, n)
        print('ok', s)
