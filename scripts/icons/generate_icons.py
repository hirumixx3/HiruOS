#!/usr/bin/env python3
"""
HiruOS 1.2 icons - ORIGINAL redraws inspired by the generic iOS-style look.
No Apple artwork was downloaded or traced; every shape below is drawn from
code (geometric primitives) by this script. Generic concepts (gear, clock,
speech bubble...) are not copied assets. See README.md for the stated limit.
Adaptive icon layers: 432x432 (108dp @4x), drawn at 1728 (supersampling 4x)
and downscaled with LANCZOS. Foreground content kept inside the central
safe zone (~264px diameter circle / squircle-safe area).
"""
import math, os, hashlib, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SS = 4                 # supersampling factor
S = 432                # final size
W = S * SS             # drawing size 1728
OUT = os.path.dirname(os.path.abspath(__file__))
FONT_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

def sc(v):  # scale scalar / tuple / list of tuples from 432-space to W-space
    if isinstance(v, (int, float)): return v * SS
    if isinstance(v, tuple): return tuple(sc(x) for x in v)
    return [sc(x) for x in v]

class C:
    """Canvas in 432-space coordinates."""
    def __init__(self, bg=(0,0,0,0)):
        self.img = Image.new("RGBA", (W, W), bg)
        self.d = ImageDraw.Draw(self.img, "RGBA")
    def _erase(self, draw_fn):
        mask = Image.new("L", (W, W), 0)
        draw_fn(ImageDraw.Draw(mask))
        a = np.array(self.img).astype(np.float32)
        m = np.array(mask).astype(np.float32) / 255.0
        a[..., 3] *= (1 - m)
        self.img = Image.fromarray(a.astype(np.uint8), "RGBA")
        self.d = ImageDraw.Draw(self.img, "RGBA")
    def ellipse(self, box, fill):
        if fill == "erase": self._erase(lambda d: d.ellipse(sc(box), fill=255))
        else: self.d.ellipse(sc(box), fill=fill)
    def circle(self, cx, cy, r, fill):
        self.ellipse([cx-r, cy-r, cx+r, cy+r], fill)
    def rrect(self, box, rad, fill, outline=None, width=1):
        if fill == "erase": self._erase(lambda d: d.rounded_rectangle(sc(box), sc(rad), fill=255))
        else: self.d.rounded_rectangle(sc(box), sc(rad), fill=fill,
                                       outline=outline, width=int(sc(width)))
    def rect(self, box, fill):
        if fill == "erase": self._erase(lambda d: d.rectangle(sc(box), fill=255))
        else: self.d.rectangle(sc(box), fill=fill)
    def poly(self, pts, fill):
        if fill == "erase": self._erase(lambda d: d.polygon(sc(pts), fill=255))
        else: self.d.polygon(sc(pts), fill=fill)
    def line(self, pts, fill, width=8, joint="curve"):
        if fill == "erase":
            self._erase(lambda d: d.line(sc(pts), fill=255, width=int(sc(width)), joint=joint))
        else:
            self.d.line(sc(pts), fill=fill, width=int(sc(width)), joint=joint)
            for p in (pts[0], pts[-1]):  # round caps
                self.circle(p[0], p[1], width/2, fill)
    def arc(self, box, a0, a1, fill, width=8):
        self.d.arc(sc(box), a0, a1, fill=fill, width=int(sc(width)))
    def text(self, cx, cy, s, size, fill, bold=True):
        f = ImageFont.truetype(FONT_B if bold else FONT_R, int(sc(size)))
        self.d.text(sc((cx, cy)), s, font=f, fill=fill, anchor="mm")
    def paste_rot(self, layer_img, cx, cy, angle):
        """Paste a W-sized RGBA layer rotated about (cx,cy) in 432-space."""
        rot = layer_img.rotate(angle, resample=Image.BICUBIC,
                               center=sc((cx, cy)))
        self.img.alpha_composite(rot)
        self.d = ImageDraw.Draw(self.img, "RGBA")
    def finish(self):
        return self.img.resize((S, S), Image.LANCZOS)

def gradient(c1, c2, diagonal=True):
    """Full-bleed gradient background canvas."""
    y, x = np.mgrid[0:W, 0:W].astype(np.float32)
    t = (x + y) / (2 * W) if diagonal else y / W
    a = np.zeros((W, W, 4), np.uint8)
    for i in range(3):
        a[..., i] = (c1[i] + (c2[i] - c1[i]) * t).astype(np.uint8)
    a[..., 3] = 255
    c = C(); c.img = Image.fromarray(a, "RGBA"); c.d = ImageDraw.Draw(c.img, "RGBA")
    return c

def solid(color):
    return C(color + (255,) if len(color) == 3 else color)

def bezier(p0, p1, p2, p3, n=40):
    pts = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        pts.append((u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
                    u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]))
    return pts

# ---------------------------------------------------------------- icons
# Each returns (background_canvas, foreground_canvas). Content in safe zone
# roughly x/y 92..340. Main fg shapes luminance > ~80, detail cut-outs dark,
# so the derived monochrome silhouette keeps internal detail as holes.

def ic_settings():
    bg = gradient((238,238,242), (196,198,206), diagonal=False)
    fg = C(); cx = cy = 216
    grey, dark = (128,130,138,255), (96,98,106,255)
    for k in range(8):  # gear teeth (own geometry)
        a = math.radians(k * 45)
        pts = []
        for r, da in [(104,-13),(126,-9),(126,9),(104,13)]:
            t = a + math.radians(da)
            pts.append((cx + r*math.cos(t), cy + r*math.sin(t)))
        fg.poly(pts, grey)
    fg.circle(cx, cy, 108, grey)
    fg.circle(cx, cy, 108, "erase") if False else None
    fg.circle(cx, cy, 84, dark)
    fg.circle(cx, cy, 46, "erase")          # hub hole shows background
    fg.arc([cx-46, cy-46, cx+46, cy+46], 0, 360, (70,72,80,255), 7)
    return bg, fg

def ic_clock():
    bg = solid((12,12,14))
    fg = C(); cx = cy = 216
    fg.circle(cx, cy, 128, (245,245,247,255))
    for k in range(12):
        a = math.radians(k * 30)
        r1 = 104 if k % 3 == 0 else 112
        fg.line([(cx+r1*math.sin(a), cy-r1*math.cos(a)),
                 (cx+120*math.sin(a), cy-120*math.cos(a))],
                (10,10,12,255), 9 if k % 3 == 0 else 6)
    # hands ~10:09, orange second hand
    for ang, ln, wd, col in [(302, 66, 15, (10,10,12,255)),
                             (54, 96, 12, (10,10,12,255)),
                             (210, 108, 6, (255,149,0,255))]:
        a = math.radians(ang)
        fg.line([(cx, cy), (cx+ln*math.sin(a), cy-ln*math.cos(a))], col, wd)
    fg.circle(cx, cy, 11, (255,149,0,255))
    fg.circle(cx, cy, 5, (10,10,12,255))
    return bg, fg

def ic_calendar():
    bg = solid((250,250,252))
    fg = C()
    fg.text(216, 138, "SEG", 52, (255,59,48,255))
    fg.text(216, 248, "21", 168, (72,72,78,255), bold=False)
    return bg, fg

def ic_camera():
    bg = gradient((240,240,244), (205,207,214), diagonal=False)
    fg = C()
    body = (104,106,114,255)
    fg.rrect([176, 128, 256, 158], 12, body)               # top bump
    fg.rrect([92, 150, 340, 302], 26, body)                # body
    fg.circle(312, 182, 10, (255,214,64,255))              # lamp dot
    fg.circle(216, 226, 62, (150,152,160,255))             # lens ring
    fg.circle(216, 226, 48, (38,40,48,255))                # lens glass
    fg.circle(216, 226, 26, (86,140,200,255))              # inner element
    fg.circle(200, 208, 11, (210,230,250,200))             # glint
    return bg, fg

def ic_photos():
    bg = solid((250,250,252))
    fg = C(); cx = cy = 216
    cols = [(255,204,0),(255,149,0),(255,59,48),(255,45,120),
            (175,82,222),(0,122,255),(52,199,89),(90,200,250)]
    for k, col in enumerate(cols):
        layer = C()
        # petal: ellipse offset from centre, own pinwheel arrangement
        layer.ellipse([cx-34, cy-128, cx+34, cy-6], col + (205,))
        fg.paste_rot(layer.img, cx, cy, -k * 45)
    return bg, fg

def ic_calculator():
    bg = solid((16,16,18))
    fg = C()
    grey, orange, light = (150,150,158,255), (255,149,0,255), (205,205,212,255)
    xs = [128, 188, 248, 308]; ys = [128, 188, 248, 308]
    for r, y in enumerate(ys):
        for cidx, x in enumerate(xs):
            col = orange if cidx == 3 else (light if r == 0 else grey)
            fg.circle(x, y, 24, col)
    return bg, fg

def ic_files():
    bg = solid((250,250,252))
    fg = C()
    fg.rrect([96, 140, 216, 176], 14, (0,140,240,255))     # folder tab
    fg.rrect([96, 160, 336, 316], 18, (10,150,250,255))    # back
    fg.poly([(96,196),(336,196),(316,316),(116,316)], (90,190,255,255))  # front flap
    fg.line([(96,196),(336,196)], (0,110,210,255), 6)
    return bg, fg

def ic_contacts():
    bg = gradient((242,242,246), (210,212,220), diagonal=False)
    fg = C()
    for i, col in enumerate([(255,149,0),(255,204,0),(52,199,89),(0,122,255)]):
        fg.rrect([306, 128+i*48, 330, 128+i*48+30], 8, col+(255,))  # side tabs
    sil = (142,144,152,255)
    fg.circle(202, 178, 52, sil)                            # head
    # shoulders: half-ellipse clipped by drawing ellipse + erase below line
    fg.ellipse([104, 238, 300, 386], sil)
    fg.rect([80, 322, 330, 432], "erase")
    return bg, fg

def _handset(fg, col):
    # Own handset outline built from beziers (classic diagonal receiver).
    pts = []
    pts += bezier((128,120),(104,150),(104,190),(128,222))
    pts += bezier((128,222),(152,264),(188,300),(232,320))
    pts += bezier((232,320),(262,334),(300,330),(318,306))
    pts += bezier((318,306),(330,288),(326,268),(308,258))
    pts += bezier((308,258),(282,244),(258,252),(246,272))
    pts += bezier((246,272),(222,254),(196,228),(180,200))
    pts += bezier((180,200),(198,186),(198,160),(182,140))
    pts += bezier((182,140),(166,120),(142,108),(128,120))
    fg.poly(pts, col)

def ic_phone():
    bg = gradient((94,230,110), (28,190,64))
    fg = C(); _handset(fg, (255,255,255,255))
    return bg, fg

def ic_messages():
    bg = gradient((94,230,110), (28,190,64))
    fg = C()
    fg.poly([(150,282),(138,340),(212,296)], (255,255,255,255))  # tail
    fg.ellipse([96, 116, 336, 300], (255,255,255,255))          # bubble
    return bg, fg

def ic_browser():
    bg = solid((250,250,252))
    fg = C(); cx = cy = 216
    fg.circle(cx, cy, 128, (0,140,250,255))
    fg.circle(cx, cy, 112, (70,175,255,255))
    for k in range(12):
        a = math.radians(k * 30)
        fg.line([(cx+96*math.sin(a), cy-96*math.cos(a)),
                 (cx+106*math.sin(a), cy-106*math.cos(a))], (255,255,255,255), 6)
    a = math.radians(45)  # needle NE red / SW white
    tip = (cx+88*math.sin(a), cy-88*math.cos(a))
    tail = (cx-88*math.sin(a), cy+88*math.cos(a))
    side = (26*math.cos(a), 26*math.sin(a))
    fg.poly([tip, (cx+side[0], cy+side[1]), (cx-side[0], cy-side[1])], (255,59,48,255))
    fg.poly([tail, (cx+side[0], cy+side[1]), (cx-side[0], cy-side[1])], (255,255,255,255))
    fg.circle(cx, cy, 12, (255,255,255,255))
    return bg, fg

def ic_weather():
    bg = gradient((40,130,250), (90,190,255), diagonal=False)
    fg = C()
    fg.circle(168, 168, 54, (255,204,0,255))               # sun
    cloud = (255,255,255,255)
    fg.circle(196, 252, 52, cloud); fg.circle(258, 236, 62, cloud)
    fg.rrect([144, 252, 322, 308], 28, cloud)
    return bg, fg

def ic_mail():
    bg = gradient((60,160,255), (0,90,240))
    fg = C()
    fg.rrect([92, 146, 340, 292], 20, (255,255,255,255))
    fg.line([(100,158),(216,240),(332,158)], (0,60,140,255), 13)
    fg.line([(104,284),(182,218)], (150,190,235,255), 9)
    fg.line([(328,284),(250,218)], (150,190,235,255), 9)
    return bg, fg

def ic_music():
    bg = gradient((255,90,110), (240,30,70))
    fg = C(); white = (255,255,255,255)
    fg.poly([(196,128),(300,104),(300,150),(196,174)], white)   # beam
    fg.rect([188, 128, 204, 292], white)                        # stem L
    fg.rect([284, 104, 300, 268], white)                        # stem R
    for (x, y) in [(168, 296), (264, 272)]:                     # note heads
        layer = C(); layer.ellipse([x-36, y-26, x+36, y+26], white)
        fg.paste_rot(layer.img, x, y, 18)
    return bg, fg

def ic_maps():
    bg = solid((232,240,220))
    bg.poly([(0,0),(210,0),(150,190),(0,260)], (178,226,170,255))   # park
    bg.poly([(300,432),(432,300),(432,432)], (170,215,250,255))     # water
    for pts, wd, col in [([(0,330),(180,250),(432,270)], 34, (255,255,255,255)),
                         ([(90,432),(190,220),(250,0)], 30, (255,255,255,255)),
                         ([(0,120),(240,150),(432,90)], 26, (255,224,130,255))]:
        bg.line(pts, col, wd)
    fg = C()
    fg.poly([(216,300),(162,214),(270,214)], (255,59,48,255))       # pin tip
    fg.circle(216, 196, 62, (255,59,48,255))
    fg.circle(216, 196, 28, (255,255,255,255))
    fg.circle(216, 196, 13, (0,122,255,255))
    return bg, fg

def ic_notes():
    bg = solid((250,250,252))
    fg = C()
    fg.rrect([108, 104, 324, 168], 10, (255,204,0,255))    # yellow header band
    for i, wd in enumerate([168, 196, 140]):
        fg.rrect([124, 206+i*46, 124+wd, 206+i*46+20], 10, (170,172,180,255))
    return bg, fg

def ic_reminders():
    bg = solid((250,250,252))
    fg = C()
    cols = [(255,149,0),(0,122,255),(255,59,48),(175,82,222)]
    for i, col in enumerate(cols):
        y = 140 + i * 52
        fg.circle(132, y, 17, col+(255,))
        fg.rrect([172, y-10, 172+[130,104,142,92][i], y+10], 10, (170,172,180,255))
    return bg, fg

def ic_store():
    bg = gradient((30,170,255), (0,90,240))
    fg = C(); white = (255,255,255,255)
    fg.line([(150,312),(216,128)], white, 34)
    fg.line([(282,312),(216,128)], white, 34)
    fg.line([(152,248),(280,248)], white, 30)
    return bg, fg

def ic_health():
    bg = solid((250,250,252))
    fg = C()
    pts = []
    for i in range(121):
        t = i / 120 * 2 * math.pi
        x = 16*math.sin(t)**3
        y = 13*math.cos(t) - 5*math.cos(2*t) - 2*math.cos(3*t) - math.cos(4*t)
        pts.append((216 + x*7.4, 216 - y*7.4))
    fg.poly(pts, (255,45,85,255))
    fg.line([(140,224),(188,224),(206,186),(230,258),(246,224),(292,224)],
            (255,255,255,255), 13)
    return bg, fg

def ic_wallet():
    bg = solid((18,18,20))
    fg = C()
    for i, col in enumerate([(255,149,0),(52,199,89),(0,160,255)]):
        fg.rrect([108, 122+i*26, 324, 200+i*26], 16, col+(255,))
    fg.rrect([100, 196, 332, 320], 20, (96,98,108,255))    # front pocket
    fg.rrect([100, 196, 332, 232], 18, (130,132,142,255))
    return bg, fg

def ic_hiruos():
    """HiruOS own mark: H pillars + slider crossbar with knob.
    Replaces the purple EvoX mark in Settings. Original design."""
    bg = gradient((10,60,110), (0,170,160))
    fg = C(); white = (255,255,255,255)
    fg.rrect([128, 112, 176, 320], 22, white)              # left pillar
    fg.rrect([256, 112, 304, 320], 22, white)              # right pillar
    fg.rrect([128, 196, 304, 228], 16, white)              # slider track
    fg.circle(216, 212, 34, (255,149,0,255))               # slider knob
    fg.circle(216, 212, 34, "erase") if False else None
    fg.arc([182,178,250,246], 0, 360, (255,255,255,255), 8)
    fg.circle(216, 212, 12, (255,255,255,255))
    return bg, fg

ICONS = [
    ("settings", "Configurações", ic_settings),
    ("clock", "Relógio", ic_clock),
    ("calendar", "Calendário", ic_calendar),
    ("camera", "Câmera", ic_camera),
    ("photos", "Fotos", ic_photos),
    ("calculator", "Calculadora", ic_calculator),
    ("files", "Arquivos", ic_files),
    ("contacts", "Contatos", ic_contacts),
    ("phone", "Telefone", ic_phone),
    ("messages", "Mensagens", ic_messages),
    ("browser", "Navegador", ic_browser),
    ("weather", "Clima", ic_weather),
    ("mail", "E-mail", ic_mail),
    ("music", "Música", ic_music),
    ("maps", "Mapas", ic_maps),
    ("notes", "Notas", ic_notes),
    ("reminders", "Lembretes", ic_reminders),
    ("store", "Loja", ic_store),
    ("health", "Saúde", ic_health),
    ("wallet", "Carteira", ic_wallet),
    ("hiruos", "HiruOS (Config.)", ic_hiruos),
]

FG_SCALE = 0.80   # glyph ~210px: inside 264px safe zone, ~73% of the
                  # 288px launcher viewport (iOS-like proportion on device)

def scale_fg(fg):
    n = int(S * FG_SCALE)
    small = fg.resize((n, n), Image.LANCZOS)
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    out.alpha_composite(small, ((S - n) // 2, (S - n) // 2))
    return out

def _t(p):  # 432-space design point -> scaled-fg point
    return (216 + (p[0] - 216) * FG_SCALE, 216 + (p[1] - 216) * FG_SCALE)

def monochrome(fg_img, slug=""):
    """Themed-icon silhouette: bright fg shapes -> white, dark detail -> hole."""
    a = np.array(fg_img).astype(np.float32)
    lum = 0.299*a[...,0] + 0.587*a[...,1] + 0.114*a[...,2]
    k = np.clip((lum - 38) / 42.0, 0, 1)                  # smooth threshold
    out = np.zeros_like(a)
    out[..., :3] = 255
    out[..., 3] = 255 * (a[..., 3] / 255.0) ** 0.6 * k    # solidify petals
    mono = Image.fromarray(out.astype(np.uint8), "RGBA")
    # Punch recognisable detail holes where bright-on-bright merged solid.
    fixes = {
        "browser": lambda d: (
            d.ellipse([_t((104,104)), _t((328,328))], outline=0, width=7),
            d.polygon([_t((278,154)), _t((234,234)), _t((198,198))], fill=0),
            d.polygon([_t((154,278)), _t((234,234)), _t((198,198))], fill=0)),
        "wallet": lambda d: [d.line([_t((108,y)), _t((324,y))], fill=0, width=5)
                             for y in (150, 176, 198)],
        "health": lambda d: d.line([_t(p) for p in
            [(140,224),(188,224),(206,186),(230,258),(246,224),(292,224)]],
            fill=0, width=11, joint="curve"),
        "maps": lambda d: d.ellipse([_t((192,172)), _t((240,220))], fill=0),
        "files": lambda d: d.line([_t((98,198)), _t((334,198))], fill=0, width=6),
    }
    if slug in fixes:
        alpha = mono.split()[3]
        fixes[slug](ImageDraw.Draw(alpha))
        mono.putalpha(alpha)
    return mono

def squircle_mask(size, exponent=4.4, inset=0.0):
    y, x = np.mgrid[0:size, 0:size].astype(np.float32)
    cx = cy = (size - 1) / 2
    r = size / 2 - inset
    v = (np.abs((x-cx)/r)**exponent + np.abs((y-cy)/r)**exponent)
    alpha = np.clip((1.0 - v) * size / 3.0, 0, 1) * 255   # soft edge
    return Image.fromarray(alpha.astype(np.uint8), "L")

def masked(icon, mask):
    out = Image.new("RGBA", icon.size, (0,0,0,0))
    out.paste(icon, (0,0), mask)
    return out

def main():
    results = {}
    for slug, label, fn in ICONS:
        bgc, fgc = fn()
        bg, fg = bgc.finish(), scale_fg(fgc.finish())
        mono = monochrome(fg, slug)
        d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
        bg.save(os.path.join(d, "ic_launcher_background.png"))
        fg.save(os.path.join(d, "ic_launcher_foreground.png"))
        mono.save(os.path.join(d, "ic_launcher_monochrome.png"))
        comp = bg.copy(); comp.alpha_composite(fg)
        comp.save(os.path.join(d, "preview_full.png"))
        results[slug] = (label, comp, bg, fg, mono)
        # safe-zone check: fg alpha bbox
        bbox = fg.split()[3].getbbox()
        print(f"{slug:12s} fg bbox={bbox}")

    # ---- preview grid: squircle-masked (Samsung-like) on dark
    cols, cell, lab = 7, 190, 34
    rows = math.ceil(len(ICONS) / cols)
    prev = Image.new("RGBA", (cols*cell+20, rows*(cell+lab)+20), (24,24,28,255))
    dr = ImageDraw.Draw(prev)
    fnt = ImageFont.truetype(FONT_R, 21)
    mask = squircle_mask(cell-24)
    for i, (slug, label, _) in enumerate(ICONS):
        comp = results[slug][1].crop((72,72,360,360)).resize((cell-24, cell-24), Image.LANCZOS)
        x = 10 + (i % cols) * cell + 12; y = 10 + (i // cols) * (cell+lab) + 6
        prev.alpha_composite(masked(comp, mask), (x, y))
        dr.text((x+(cell-24)/2, y+cell-24+16), label, font=fnt,
                fill=(235,235,240,255), anchor="mm")
    prev.save(os.path.join(OUT, "preview.png"))

    # ---- comparison sheet: full square / squircle / circle / monochrome
    sel = ["settings", "clock", "photos", "phone", "browser", "hiruos"]
    cell = 210; head = 44
    sheet = Image.new("RGBA", (4*cell+20, len(sel)*cell+head+10), (245,245,248,255))
    dr = ImageDraw.Draw(sheet)
    for j, t in enumerate(["quadrado cheio", "squircle Samsung", "círculo", "monochrome"]):
        dr.text((10+j*cell+cell/2, 24), t, font=ImageFont.truetype(FONT_B, 22),
                fill=(30,30,36,255), anchor="mm")
    sq = squircle_mask(cell-30)
    circ = Image.new("L", (cell-30, cell-30), 0)
    ImageDraw.Draw(circ).ellipse([0,0,cell-31,cell-31], fill=255)
    for i, slug in enumerate(sel):
        _, comp, bg, fg, mono = results[slug]
        y = head + i*cell + 8
        view = comp.crop((72,72,360,360))   # launcher viewport
        variants = [comp, masked(view, sq.resize((288,288), Image.LANCZOS)),
                    masked(view, circ.resize((288,288), Image.LANCZOS)), None]
        for j, v in enumerate(variants):
            x = 10 + j*cell + 15
            if v is None:  # monochrome white on dark tile
                tile = Image.new("RGBA", (cell-30, cell-30), (40,40,48,255))
                tile.alpha_composite(mono.crop((72,72,360,360)).resize((cell-30, cell-30), Image.LANCZOS))
                sheet.alpha_composite(masked(tile, sq), (x, y))
            else:
                sheet.alpha_composite(v.resize((cell-30, cell-30), Image.LANCZOS), (x, y))
    sheet.save(os.path.join(OUT, "preview_compare.png"))
    print("OK", len(ICONS), "icons")

if __name__ == "__main__":
    main()
