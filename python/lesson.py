import csv, math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def check(ok,msg):
    if not ok:raise ValueError(msg)
def lesson():
    with (ROOT/'datasets/corners.csv').open() as f:
        pts=[list(map(float,row)) for row in list(csv.reader(f))[1:]]
    errors=[math.hypot(600*x/z+320-u,600*y/z+240-v) for x,y,z,u,v in pts]
    rmse=math.sqrt(sum(e*e for e in errors)/len(errors))
    check(len(pts)==40 and abs(rmse-math.sqrt(.05))<1e-8,'synthetic example')
    print(f'PASS synthetic points={len(pts)} RMSE={rmse:.6f} px')

if __name__=='__main__':lesson()
