import sys,csv,math,os,numpy as np
sys.path.insert(0,"Thunderhill"); import aerial
aerial.CACHE="Sonoma/aerial/cache"
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
A=float(sys.argv[1]); B=float(sys.argv[2]); out=sys.argv[3]; step=int(sys.argv[4]) if len(sys.argv)>4 else 20
L=list(csv.DictReader(open("AiM/sonoma/line.csv")))
lap=float(L[-1]["dist_m"])+2
d=np.array([float(r["dist_m"]) for r in L]); lat=np.array([float(r["lat"]) for r in L]); lon=np.array([float(r["lon"]) for r in L])
s=np.where(d>lap/2,d-lap,d); sel=(s>=A)&(s<=B)
m=0.00025
img,(X0,Y0,X1,Y1)=aerial.photo(lat[sel].min()-m,lat[sel].max()+m,lon[sel].min()-m,lon[sel].max()+m)
def P(la,lo):
    x,y=aerial.merc(la,lo); return (x-X0)/(X1-X0)*img.width,(Y1-y)/(Y1-Y0)*img.height
fig,ax=plt.subplots(figsize=(img.width/30,img.height/30)); ax.imshow(img)
pts=[P(a,b) for a,b in zip(lat[sel],lon[sel])]; pass
for k in range(int(A),int(B)+1,step):
    i=int(np.argmin(abs(s-k))); x,y=P(lat[i],lon[i]); ax.plot(x,y,"o",color="yellow",ms=3); ax.text(x+5,y-3,str(k),color="yellow",fontsize=8)
x,y=P(38.161562,-122.454694); ax.plot(x,y,"x",color="red",ms=12,mew=2)
ax.set_axis_off(); fig.savefig(out,dpi=80,bbox_inches="tight"); print(img.size)
