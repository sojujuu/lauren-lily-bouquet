# Anatomical morpho butterfly point model.
# Wing outlines traced from morpho silhouette proportions:
# elongated forewing with rounded apex, broad scalloped hindwing,
# black margin with pale spots, blue gradient + veins on top,
# brown eyespotted underside stored as second color per point.
import numpy as np

FORE = [(0.04,0.40),(0.30,0.52),(0.68,0.50),(0.98,0.36),(1.12,0.14),
        (1.04,-0.04),(0.78,-0.14),(0.42,-0.18),(0.12,-0.12),(0.04,0.08)]
HIND = [(0.04,-0.04),(0.40,-0.10),(0.76,-0.22),(0.92,-0.44),(0.88,-0.66),
        (0.62,-0.86),(0.32,-0.90),(0.10,-0.70),(0.04,-0.34)]
EYESPOTS = [(0.72,0.18),(0.55,-0.38),(0.38,-0.62),(0.78,-0.52)]

def in_poly(x,z,poly):
    inside=np.zeros(len(x),bool);n=len(poly)
    for i in range(n):
        x1,z1=poly[i];x2,z2=poly[(i+1)%n]
        cond=((z1>z)!=(z2>z))&(x<(x2-x1)*(z-z1)/((z2-z1)+1e-9)+x1)
        inside^=cond
    return inside

def wing_points(side,poly,n,rng):
    xs=[];zs=[]
    while sum(len(a) for a in xs)<n:
        x=rng.uniform(0.03,1.14,n);z=rng.uniform(-0.92,0.56,n)
        m=in_poly(x,z,poly);xs.append(x[m]);zs.append(z[m])
    x=np.concatenate(xs)[:n];z=np.concatenate(zs)[:n]
    y=0.045*np.sin(np.clip(x/1.1,0,1)*np.pi)-0.02*(z**2)
    return side*x,y,z,x,z

def build(rng):
    pts=[];top=[];under=[];flags=[]
    for side in (-1,1):
        for poly,n in ((FORE,5200),(HIND,4600)):
            x,y,z,ax,az=wing_points(side,poly,n,rng)
            pts.append(np.stack([x,y,z],1))
            r=np.clip(np.sqrt((ax/1.12)**2+((az-0.02)/0.95)**2),0,1)
            c=np.zeros((n,3));u=np.zeros((n,3))
            center=np.array([120,215,255.]);mid=np.array([35,120,245.])
            deep=np.array([10,35,120.]);margin=np.array([22,16,12.])
            for i in range(n):
                if r[i]<.5:c[i]=center+(mid-center)*(r[i]/.5)
                elif r[i]<.86:c[i]=mid+(deep-mid)*((r[i]-.5)/.36)
                else:c[i]=margin
                # pale marginal spots
                if r[i]>.9 and np.sin(az[i]*34)>0.75:c[i]=[225,220,205]
                # veins radiating from base
                ang=np.arctan2(az[i]-0.05,ax[i])
                if min(abs(ang-a) for a in (-0.9,-0.45,0.0,0.45,0.85))<0.035:
                    c[i]*=0.55
                # underside: brown bands + eyespots
                band=0.5+0.5*np.sin(ax[i]*9+az[i]*4)
                u[i]=np.array([96,70,44.])*(0.75+0.45*band)
                for ex,ez in EYESPOTS:
                    d=np.hypot(ax[i]-ex,az[i]-ez)
                    if d<0.055:u[i]=[30,20,14]
                    elif d<0.085:u[i]=[215,190,140]
                    elif d<0.115:u[i]=[70,48,28]
            top.append(c.astype(np.uint8));under.append(u.astype(np.uint8))
    # segmented body: thorax thick, abdomen tapering with rings
    n=1400;z=rng.uniform(-0.78,0.52,n)
    rad=np.where(z>0.05,0.085-0.05*(z-0.05),0.075+0.055*z)
    rad=np.clip(rad,0.018,0.09)
    th=rng.uniform(0,2*np.pi,n)
    pts.append(np.stack([rad*np.cos(th),rad*np.sin(th)+0.03,z],1))
    ring=(np.sin(z*46)>0.4).astype(float)
    bc=np.tile(np.array([96,74,54.]),(n,1))*(0.75+0.5*ring)[:,None]
    top.append(bc.astype(np.uint8));under.append(bc.astype(np.uint8))
    # head with eyes
    n=420;th=rng.uniform(0,2*np.pi,n);ph=rng.uniform(0,np.pi,n)
    hx=0.075*np.sin(ph)*np.cos(th);hy=0.075*np.cos(ph)+0.05
    hz=0.60+0.075*np.sin(ph)*np.sin(th)
    pts.append(np.stack([hx,hy,hz],1))
    eye=(np.abs(hx)>0.045)&(hz>0.60)
    hc=np.tile(np.array([84,64,46.]),(n,1));hc[eye]=[12,10,10]
    top.append(hc.astype(np.uint8));under.append(hc.astype(np.uint8))
    # clubbed antennae
    for side in (-1,1):
        tt=np.linspace(0,1,160)
        ax=side*(0.03+0.24*tt);ay=0.09+0.20*tt;az=0.66+0.30*tt
        pts.append(np.stack([ax,ay,az],1))
        ac=np.tile(np.array([52,40,30.]),(160,1))
        ac[tt>0.88]=[30,22,16]
        top.append(ac.astype(np.uint8));under.append(ac.astype(np.uint8))
        # club tip blob
        n=90;th=rng.uniform(0,2*np.pi,n);ph=rng.uniform(0,np.pi,n)
        pts.append(np.stack([side*0.27+0.035*np.sin(ph)*np.cos(th),
                             0.29+0.035*np.cos(ph),
                             0.96+0.05*np.sin(ph)*np.sin(th)],1))
        cc=np.tile(np.array([30,22,16.]),(n,1))
        top.append(cc.astype(np.uint8));under.append(cc.astype(np.uint8))
    # six legs: femur out, tibia down, tarsus foot (flag=1)
    for side in (-1,1):
        for i,z0 in enumerate((0.34,0.12,-0.10)):
            tt=np.linspace(0,1,46)
            lx=side*(0.04+0.17*np.sin(tt*np.pi*0.62))
            ly=-0.02-0.19*tt+0.05*np.sin(tt*np.pi)
            lz=z0+(i-1)*0.16*tt
            pts.append(np.stack([lx,ly,lz],1))
            lc=np.tile(np.array([74,58,42.]),(46,1))
            top.append(lc.astype(np.uint8));under.append(lc.astype(np.uint8))
    # proboscis: curled tube under head (flag=2), extends when feeding
    tt=np.linspace(0,1,80)
    pts.append(np.stack([0.02*np.sin(tt*9),-0.02-0.10*tt,
                         0.62+0.16*tt],1))
    pc=np.tile(np.array([70,52,36.]),(80,1))
    top.append(pc.astype(np.uint8));under.append(pc.astype(np.uint8))
    total=sum(len(p) for p in pts)
    flag=np.zeros(total,np.uint8);flag[-356:-80]=1;flag[-80:]=2
    return (np.concatenate(pts).astype(np.float32),
            np.concatenate(top).astype(np.uint8),
            np.concatenate(under).astype(np.uint8),flag)
