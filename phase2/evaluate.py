from pathlib import Path
import csv,math,json
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import label,find_objects
p=Path(__file__).resolve().parent
im=Image.open(p/'raw.png').convert('RGB')
r,g,b=np.asarray(im,dtype=float).transpose(2,0,1)
mask=(r>70)&(r>1.5*g)&(r>1.5*b)
labels,count=label(mask)
centers=[]
for idx,sl in enumerate(find_objects(labels),1):
    if sl is None:continue
    yy,xx=np.nonzero(labels[sl]==idx)
    if len(xx)>=20:centers.append((xx.mean()+sl[1].start+.5,yy.mean()+sl[0].start+.5))
rows=[]; draw=ImageDraw.Draw(im)
assert len(centers)==5,centers
for rec in csv.DictReader((p/'reference.csv').open()):
    x,y,z=map(float,[rec[k] for k in 'xyz'])
    u,v=320+320*x/z,240+320*y/z
    assert (u,v)==(float(rec['u']),float(rec['v']))
    obs=min(centers,key=lambda c:math.dist(c,(u,v)))
    centers.remove(obs)
    rows.append(dict(id=rec['id'],reference=[u,v],observed=list(obs),error_px=math.dist(obs,(u,v))))
    draw.ellipse((u-12,v-12,u+12,v+12),outline='cyan',width=2)
    draw.line((u-4,v,u+4,v),fill='cyan');draw.line((u,v-4,u,v+4),fill='cyan')
    draw.text((u+14,v-10),rec['id'],fill='white',stroke_width=1,stroke_fill='black')
im.save(p/'overlay.png')
(p/'errors.json').write_text(json.dumps(rows,indent=2))
print(rows)
assert max(row['error_px'] for row in rows)<=2
