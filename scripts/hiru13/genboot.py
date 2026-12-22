import os, math, zipfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=os.path.expanduser('~/evox_r8q/vendor/lineage/bootanimation/prebuilts')
W,H=1080,2400
def font(sz):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
def frame(t, mode):
    img=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(img,'RGBA')
    cx,cy=W//2,H//2-120
    if mode=='prism':
        # rotating prism triangle, spectrum edges
        r=300+int(30*math.sin(t*math.pi*2))
        pts=[(cx+r*math.cos(-math.pi/2+t*1.2+i*2*math.pi/3),cy+r*math.sin(-math.pi/2+t*1.2+i*2*math.pi/3)) for i in range(3)]
        cols=[(0,220,255),(255,0,180),(255,220,0)]
        for i in range(3):
            d.line([pts[i],pts[(i+1)%3]],fill=cols[i]+(255,),width=14)
        d.polygon(pts,fill=(255,255,255,28))
        sub='PRISM'
    else:
        # neon pulsing rings
        for k in range(4):
            rr=180+k*90+int(26*math.sin(t*math.pi*2-k))
            col=[(0,255,200),(0,180,255),(180,0,255),(255,0,140)][k]
            d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr],outline=col+(230,),width=10)
        sub='NEON'
    img=img.filter(ImageFilter.GaussianBlur(2))
    d=ImageDraw.Draw(img,'RGBA')
    f=font(150); txt='HiruOS'
    bb=d.textbbox((0,0),txt,font=f); d.text(((W-(bb[2]-bb[0]))/2,cy+430),txt,font=f,fill=(255,255,255,255))
    f2=font(54); bb=d.textbbox((0,0),sub,font=f2)
    d.text(((W-(bb[2]-bb[0]))/2,cy+620),sub,font=f2,fill=(180,220,255,255))
    # progress bar
    bw=int(560*min(1,t*1.4)); d.rounded_rectangle([cx-280,cy+760,cx-280+bw,cy+776],8,fill=(255,255,255,255))
    return img
for mode,name in [('prism','bootanimation_prism.zip'),('neon','bootanimation_prism_dynamic.zip')]:
    path=os.path.join(R,name)
    with zipfile.ZipFile(path,'w',zipfile.ZIP_STORED) as z:
        z.writestr('desc.txt',f'{W} {H} 30\np 1 0 part0\np 0 0 part1\n')
        for i in range(45):
            import io; b=io.BytesIO(); frame(i/44,mode).save(b,'PNG',optimize=True)
            z.writestr(f'part0/{i:04d}.png',b.getvalue())
        for i in range(30):
            import io; b=io.BytesIO(); frame(0.85+0.15*math.sin(i/29*math.pi*2),mode).save(b,'PNG',optimize=True)
            z.writestr(f'part1/{i:04d}.png',b.getvalue())
    print(name,os.path.getsize(path))
# register in prebuilts.mk + rename entries
p=os.path.join(R,'prebuilts.mk'); s=open(p).read()
if 'bootanimation_prism.zip' not in s:
    s=s.rstrip()+' \\\n    vendor/lineage/bootanimation/prebuilts/bootanimation_prism.zip:$(TARGET_COPY_OUT_PRODUCT)/media/bootanimation_prism.zip \\\n    vendor/lineage/bootanimation/prebuilts/bootanimation_prism_dynamic.zip:$(TARGET_COPY_OUT_PRODUCT)/media/bootanimation_prism_dynamic.zip\n'
    open(p,'w').write(s); print('prebuilts.mk updated')
p2=os.path.expanduser('~/evox_r8q/packages/apps/Evolver/res/values/evolution_arrays.xml'); s=open(p2).read()
s=s.replace('<item>Prism (HiruOS)</item>','<item>HiruOS Prism</item>').replace('<item>Dynamic Prism (HiruOS)</item>','<item>HiruOS Neon</item>')
open(p2,'w').write(s); print('arrays renamed')
