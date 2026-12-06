import cv2, numpy as np, math
W,H=720,1280
import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data')+'/'
BM=cv2.imread(D+'bmng.jpg').astype(np.float32)
SR=cv2.imread(D+'shadedrelief.jpg',0).astype(np.float32)
DET=SR/(cv2.GaussianBlur(SR,(0,0),7)+8)           # local relief detail around 1.0
DET=np.clip(DET,0.55,1.6)
bh,bw=BM.shape[:2]; sh_,sw_=SR.shape
xx,yy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def maps(c):
    lon=c[0]+(xx-W/2)/c[2]
    mer=c[1]+(H/2-yy)/c[2]
    lat=np.degrees(2*np.arctan(np.exp(np.radians(mer)))-math.pi/2)
    return ((lon+180)/360*bw-0.5).astype(np.float32), ((90-lat)/180*bh-0.5).astype(np.float32)
def bg_sat(c):
    mx,my=maps(c)
    a=cv2.remap(BM,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
    z=sw_/bw
    d=cv2.remap(DET,mx*z+(z-1)/2,my*z+(z-1)/2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    # detail only on land (land is brighter/greener than deep ocean): weight by blue-vs-green
    b,g,r=a[...,0],a[...,1],a[...,2]
    land=np.clip((g+r-1.2*b-10)/60,0,1)[...,None]
    out=a*(1+(d[...,None]-1)*1.1*land)
    out=np.clip((out-128)*1.12+128+6,0,255)
    return out[...,::-1].astype(np.uint8)
