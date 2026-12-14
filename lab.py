"""Static teaching lab. No network or external data paths."""
from pathlib import Path
import csv,hashlib,math,sys,importlib.util,importlib.metadata
ROOT=Path(__file__).resolve().parent
SCENE=ROOT/'Calibration_Room_Preview.usda'
def check(ok,msg):
    if not ok:raise ValueError(msg)
def verify():
    for line in (ROOT/'SHA256SUMS').read_text().splitlines():
        h,name=line.split('  ',1)
        p=ROOT/name
        check(p.resolve()==p and ROOT in p.parents and p.is_file(),name)
        check(hashlib.sha256(p.read_bytes()).hexdigest()==h,name)
    import runpy
    for name,body in runpy.run_path(str(ROOT/'build.py'))['resources']().items():
        check((ROOT/name).read_bytes()==body.encode(),name)
    print('PASS integrity and deterministic rebuild')

def lesson():
    with (ROOT/'data/corners.csv').open() as f:
        pts=[list(map(float,row)) for row in list(csv.reader(f))[1:]]
    errors=[math.hypot(600*x/z+320-u,600*y/z+240-v) for x,y,z,u,v in pts]
    rmse=math.sqrt(sum(e*e for e in errors)/len(errors))
    check(len(pts)==40 and abs(rmse-math.sqrt(.05))<1e-8,'synthetic example')
    print(f'PASS synthetic points={len(pts)} RMSE={rmse:.6f} px')

def usd():
    from pxr import Usd,UsdGeom,UsdUtils
    layers,assets,missing=UsdUtils.ComputeAllDependencies(str(SCENE))
    check({Path(x.realPath).resolve() for x in layers}=={SCENE,ROOT/'assets/Grid.usda'} and not assets and not missing,'USD closure')
    s=Usd.Stage.Open(str(SCENE))
    check(UsdGeom.GetStageMetersPerUnit(s)==1 and UsdGeom.GetStageUpAxis(s)=='Z','units')
    boards=[p for p in s.GetDefaultPrim().GetChildren() if p.GetName().startswith('Board_')]
    check(len(boards)==12 and all(len(p.GetChildren())==55 for p in boards),'boards')
    check(sum(p.IsA(UsdGeom.Camera) for p in s.Traverse())==3,'views')
    check(sum(p.GetTypeName()=='RectLight' for p in s.Traverse())==4,'lights')
    print('PASS OpenUSD 2 layers, 12 boards, 3 cameras, 4 lights, no external assets')

def runtime():
    try:v=importlib.metadata.version('isaacsim')
    except importlib.metadata.PackageNotFoundError:v='unavailable'
    print('Isaac Sim',v)
    return v.startswith('6.0.1') and importlib.util.find_spec('isaacsim') is not None

def launch():
    if not runtime():sys.exit(77)
    import os
    if sys.platform.startswith('linux') and not (os.getenv('DISPLAY') or os.getenv('WAYLAND_DISPLAY')):
        sys.exit(77)
    sys.argv=sys.argv[:1]
    from isaacsim import SimulationApp
    app=SimulationApp({'headless':False,'width':1280,'height':850})
    try:
        import omni.usd
        from omni.kit.viewport.utility import get_active_viewport
        ctx=omni.usd.get_context()
        ctx.open_stage(str(SCENE))
        for _ in range(180):
            app.update()
            stage=ctx.get_stage()
            if stage and stage.GetPrimAtPath('/World/Overview') and get_active_viewport():break
        else:raise RuntimeError('stage not ready')
        get_active_viewport().camera_path='/World/Overview'
        while app.is_running():app.update()
    finally:app.close()

if __name__=='__main__':
    mode=sys.argv[1]
    verify()
    lesson()
    if mode=='launch':launch()
    elif mode in ('verify','usd'):
        runtime()
        if importlib.util.find_spec('pxr'):usd()
        elif mode=='usd':sys.exit(77)
        else:print('SKIP OpenUSD (pxr unavailable)')
