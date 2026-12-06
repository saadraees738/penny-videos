import sys,math,json,os,subprocess,cv2,numpy as np,pycountry
ENG=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,ENG)
import sat
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1350
sat.W,sat.H=W,H
sat.xx,sat.yy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
cj=json.load(open(os.path.join(ENG,'data','countries.json')))
OV={'Turkey':'tr','S. Sudan':'ss','Solomon Is.':'sb','W. Sahara':'eh','Eq. Guinea':'gq','Dominican Rep.':'do','Dem. Rep. Congo':'cd','Central African Rep.':'cf','Bosnia and Herz.':'ba','Antigua and Barb.':'ag','St. Kitts and Nevis':'kn','St. Vin. and Gren.':'vc','Marshall Is.':'mh','Congo':'cg','Republic of the Congo':'cg','Czechia':'cz','Russia':'ru','Czech Rep.':'cz','Macedonia':'mk','North Macedonia':'mk','Kosovo':'xk','Taiwan':'tw','Palestine':'ps','Ivory Coast':'ci',"Côte d'Ivoire":'ci','eSwatini':'sz','Eswatini':'sz','Swaziland':'sz','Cape Verde':'cv','Cabo Verde':'cv','Gambia':'gm','The Gambia':'gm','Bahamas':'bs','Vatican':'va','Brunei':'bn','Syria':'sy','Laos':'la','Moldova':'md','Iran':'ir','Venezuela':'ve','Bolivia':'bo','Tanzania':'tz','South Korea':'kr','North Korea':'kp','Vietnam':'vn','Micronesia':'fm','Fed. Sts. Micronesia':'fm'}
def code(n):
    if n in OV: return OV[n]
    try: return pycountry.countries.lookup(n).alpha_2.lower()
    except LookupError: return None
def flag(c,w=44):
    p='/tmp/fl/png/%s.png'%c
    if not os.path.exists(p):
        svg='/tmp/fl/node_modules/flag-icons/flags/4x3/%s.svg'%c
        if not os.path.exists(svg): return None
        subprocess.run(['rsvg-convert','-w','400',svg,'-o',p])
    f=cv2.imread(p); 
    if f is None: return None
    return cv2.resize(f,(w,int(w*0.75)),interpolation=cv2.INTER_AREA)
def merc(l): return math.degrees(math.log(math.tan(math.pi/4+math.radians(max(-84,min(84,l)))/2)))
FB='/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf'
F=lambda s:ImageFont.truetype(FB,s)
def build(out,title,sub,C0,LAT0,PPD,fills,default,labels_for,facts,lonlat_clip=None,extra_labels=(),skip_labels=(),gold=(255,205,60),legend=None,minlab=0,sizeboost=1.0,label_pos={},legend_xy=(50,240)):
    def P(lo,la): return (W/2+(lo-C0)*PPD, H/2-(merc(la)-merc(LAT0))*PPD)
    bg=sat.bg_sat((C0,merc(LAT0),PPD))[...,::-1].astype(np.float32)
    bl=cv2.GaussianBlur(bg,(0,0),2.2); gr=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(H,W)).astype(np.float32),(0,0),1.0)[...,None]*12
    bg=np.clip(bg+1.5*(bg-bl)+gr,0,255)
    # saturate + brighten
    hsv=cv2.cvtColor(bg.astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32); hsv[...,1]*=1.25; hsv[...,2]*=1.12
    img=cv2.cvtColor(np.clip(hsv,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
    def polys(n,clip=True):
        g=cj[n];co=g['coordinates'];ps=[co] if g['type']=='Polygon' else co
        return [np.array([P(x,y) for x,y in p[0]],np.float32) for p in ps]
    SS=2
    def smask(ps):
        f=np.zeros((H*SS,W*SS),np.uint8)
        for p in ps: cv2.fillPoly(f,[(p*SS).astype(np.int32)],255,cv2.LINE_AA)
        return cv2.GaussianBlur(cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),0.6)
    items=[]
    rings=np.zeros((H,W),np.float32)
    for n in cj:
        ps=polys(n)
        if not any(p[:,0].max()>0 and p[:,0].min()<W and p[:,1].max()>0 and p[:,1].min()<H for p in ps): continue
        st=fills.get(n,default)
        if st is None: continue
        f=smask(ps)
        if f.max()<0.05: continue
        col=np.array(st[::-1],np.float32); a=(f*0.80)[...,None]
        img=img*(1-a)+col*a
        k=np.ones((3,3),np.uint8); rings=np.maximum(rings,cv2.GaussianBlur(cv2.dilate(f,k)-cv2.erode(f,k),(0,0),0.5))
        items.append((n,ps,f))
    r=np.clip(rings*1.3,0,1)[...,None]; img=img*(1-r*0.7)+np.array([255,255,255],np.float32)*r*0.7
    # vignette top for title
    g=np.ones((H,1,1),np.float32)
    for y in range(H):
        t=max(0,(300-y)/300); b=max(0,(y-(H-380))/380); g[y]=1-0.35*t-0.5*b
    img*=g
    im=Image.fromarray(img.clip(0,255).astype(np.uint8)[...,::-1]); d=ImageDraw.Draw(im)
    def T(xy,s,f,fill=(255,255,255),sw=4,anchor='mm'): d.text(xy,s,font=f,fill=fill,stroke_width=sw,stroke_fill=(0,0,0),anchor=anchor)
    # labels + flags
    placed=[]
    def free(b):
        for q in placed:
            if not(b[2]<q[0] or b[0]>q[2] or b[3]<q[1] or b[1]>q[3]): return False
        return True
    for n,ps,f in sorted(items,key=lambda t:-t[2].sum()):
        if n in skip_labels or n not in labels_for: continue
        big=max(ps,key=lambda p:cv2.contourArea(p))
        area=cv2.contourArea(big)
        m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[big.astype(np.int32)],255)
        dist=cv2.distanceTransform(m,cv2.DIST_L2,5); ys,xs=np.unravel_index(dist.argmax(),dist.shape)
        label=labels_for[n]
        if n in label_pos: xs,ys=[int(v) for v in P(*label_pos[n])]
        fs=int(max(11,min(34,math.sqrt(area)/ (len(label)**0.5*2.2)*sizeboost)))
        if math.sqrt(area)<minlab: continue
        if n in label_pos: fs=max(fs,22)
        fo=F(fs); tb=d.textbbox((xs,ys),label,font=fo,anchor='mm',stroke_width=3)
        c=code(n); fw=int(max(22,fs*1.25)); fl=flag(c,fw) if c else None
        fh=fl.shape[0] if fl is not None else 0
        box=(tb[0],tb[1]-(fh+3 if fl is not None else 0),tb[2],tb[3])
        if not free(box):
            continue
        placed.append(box)
        T((xs,ys),label,fo,sw=3)
        if fl is not None:
            fx=int(xs-fw/2); fy=int(tb[1]-fh-3)
            if 0<=fx and fx+fw<W and 0<=fy and fy+fh<H:
                arr=np.array(im); arr[fy:fy+fh,fx:fx+fw]=fl[...,::-1]; cv2.rectangle(arr,(fx,fy),(fx+fw,fy+fh),(0,0,0),1); im=Image.fromarray(arr); d=ImageDraw.Draw(im)
    for s_,lo,la,fs,col in extra_labels:
        x,y=P(lo,la); T((x,y),s_,F(fs),col,3)
    # title block
    d.rounded_rectangle((40,70,W-40,215),30,fill=(10,25,80),outline=gold,width=5)
    T((W/2,125),title,F(66 if len(title)<24 else 54),gold,5)
    T((W/2,183),sub,F(36),(255,255,255),3)
    d.rounded_rectangle((W/2-170,12,W/2+170,58),23,fill=(255,255,255),outline=(0,0,0),width=3)
    d.text((W/2,36),'DEGREES NORTH',font=F(28),fill=(10,20,40),anchor='mm')
    if legend:
        y=legend_xy[1]; lx=legend_xy[0]
        for col,txt in legend:
            d.rounded_rectangle((lx,y,lx+42,y+36),8,fill=col,outline=(0,0,0),width=3); T((lx+56,y+18),txt,F(28),sw=4,anchor='lm'); y+=48
    # compass
    cx,cy=W-90,285
    d.ellipse((cx-40,cy-40,cx+40,cy+40),fill=(10,25,80),outline=gold,width=4)
    d.polygon([(cx,cy-32),(cx-10,cy),(cx+10,cy)],fill=gold); d.polygon([(cx,cy+32),(cx-10,cy),(cx+10,cy)],fill=(190,190,190)); T((cx,cy-54),'N',F(22),gold,3)
    # facts bars
    y0=H-195
    for i,(k,v) in enumerate(facts):
        y=y0+i*62
        d.rounded_rectangle((60,y,W-60,y+52),16,fill=(10,25,80),outline=gold,width=3)
        T((84,y+26),k,F(24),gold,2,'lm'); T((W-84,y+26),v,F(28),(255,255,255),3,'rm')
    im.save(out,quality=93)
    return im
