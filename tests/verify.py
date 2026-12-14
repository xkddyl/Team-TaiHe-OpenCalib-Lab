import hashlib,importlib.util,importlib.metadata,runpy,sys,re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
scene=root/'scenes/Room.usda'
def check(value,name):
    if not value:raise ValueError(name)
def verify():
    for line in (root/'SHA256SUMS').read_text().splitlines():
        h,k=line.split('  ',1)
        p=root/k
        check(p.resolve()==p and root in p.parents and p.is_file(),k)
        check(hashlib.sha256(p.read_bytes()).hexdigest()==h,k)
        if p.suffix=='.py':compile(p.read_bytes(),k,'exec')
    txt=scene.read_text()
    check('@' not in txt and 'subLayers' not in txt,'standalone room')
    check(txt.count('def Cube ')==6 and txt.count('def Camera ')==3 and txt.count('def RectLight ')==4,'layout')
    runpy.run_path(str(root/'python/lesson.py'))['lesson']()
    print('PASS manifest, Python sources, self-contained room')
def usd():
    from pxr import Usd,UsdGeom as G,UsdUtils
    layers,assets,missing=UsdUtils.ComputeAllDependencies(str(scene))
    check([Path(x.realPath) for x in layers]==[scene] and not assets and not missing,'USD dependency closure')
    s=Usd.Stage.Open(str(scene))
    check(G.GetStageMetersPerUnit(s)==1 and G.GetStageUpAxis(s)=='Z','units')
    check(len(s.GetPrimAtPath('/World/Room').GetChildren())==6,'room')
    for k in ['Top','Panorama','Observation']:
        check(s.GetPrimAtPath('/World/Cameras/'+k).IsA(G.Camera),k)
    check(sum(p.GetTypeName()=='RectLight' for p in s.Traverse())==4,'lights')
    print('PASS OpenUSD',Usd.GetVersion(),'1 layer, 6 surfaces, 4 lights, 3 views, no unresolved assets')
def runtime():
    try:v=importlib.metadata.version('isaacsim')
    except importlib.metadata.PackageNotFoundError:v='unavailable'
    print('Isaac Sim',v)
    return v.startswith('6.0.1') and importlib.util.find_spec('isaacsim') is not None
if __name__=='__main__':
    verify()
    runtime()
    if importlib.util.find_spec('pxr'):usd()
    elif sys.argv[1:] == ['--usd']:sys.exit(77)
    else:print('SKIP OpenUSD: pxr unavailable')
