"""Display only the distributable original room shell."""
from pathlib import Path
import os,runpy,sys
root=Path(__file__).resolve().parents[1]
lab=runpy.run_path(str(root/'tests/verify.py'))
lab['verify']()
if not lab['runtime']() or not (os.environ.get('DISPLAY') or os.environ.get('WAYLAND_DISPLAY')):
    sys.exit(77)
from isaacsim import SimulationApp
app=SimulationApp({'headless':False,'width':1280,'height':720})
try:
    import omni.usd
    from omni.kit.viewport.utility import get_active_viewport
    ctx=omni.usd.get_context()
    ctx.open_stage(str(root/'scenes/Room.usda'))
    for _ in range(300):
        app.update()
        stage=ctx.get_stage()
        if stage and stage.GetPrimAtPath('/World/Cameras/Panorama') and get_active_viewport():break
    else:raise RuntimeError('stage not ready')
    get_active_viewport().camera_path='/World/Cameras/Panorama'
    while app.is_running():app.update()
finally:app.close()
