from pathlib import Path
import csv
from isaacsim import SimulationApp
app = SimulationApp({"headless":False,"renderer":"RaytracedLighting"})
try:
    import omni.usd
    import omni.replicator.core as rep
    from pxr import Usd, UsdGeom, UsdShade, Gf, Sdf
    from PIL import Image
    import numpy as np
    root=Path(__file__).resolve().parent
    scene=root/'Bench.usda'
    stage=Usd.Stage.CreateNew(str(scene))
    stage.GetRootLayer().subLayerPaths=['../Calibration_Room_Preview.usda']
    table=UsdGeom.Cube.Define(stage,'/World/Bench/Table')
    table.CreateSizeAttr(1)
    table.AddTranslateOp().Set((0,0,0.8))
    table.AddScaleOp().Set((3.8,2.9,0.1))
    table.CreateDisplayColorAttr([(0.09,0.12,0.14)])
    camera=UsdGeom.Camera.Define(stage,'/World/Bench/Camera')
    camera.AddTranslateOp().Set((0,0,3))
    camera.CreateHorizontalApertureAttr(32)
    camera.CreateVerticalApertureAttr(24)
    camera.CreateFocalLengthAttr(16)
    mat=UsdShade.Material.Define(stage,'/World/Bench/Red')
    sh=UsdShade.Shader.Define(stage,'/World/Bench/Red/Shader')
    sh.CreateIdAttr('UsdPreviewSurface')
    for key,value in [('diffuseColor',(0.65,0.001,0.001)),('emissiveColor',(0.3,0,0))]:
        sh.CreateInput(key,Sdf.ValueTypeNames.Color3f).Set(value)
    mat.CreateSurfaceOutput().ConnectToSource(sh.ConnectableAPI(),'surface')
    for row in csv.DictReader((root/'reference.csv').open()):
        x,y,z=[float(row[k]) for k in 'xyz']
        point=UsdGeom.Cylinder.Define(stage,'/World/Bench/'+row['id'])
        point.CreateHeightAttr(0.002)
        point.CreateRadiusAttr(0.045)
        point.AddTranslateOp().Set((x,-y,3-z-0.001))
        UsdShade.MaterialBindingAPI.Apply(point.GetPrim()).Bind(mat)
    stage.GetRootLayer().Save()
    ctx=omni.usd.get_context()
    assert ctx.open_stage(str(scene))
    for _ in range(8):app.update()
    prod=rep.create.render_product('/World/Bench/Camera',(640,480))
    rgb=rep.AnnotatorRegistry.get_annotator('rgb')
    rgb.attach(prod)
    for _ in range(8):rep.orchestrator.step(rt_subframes=4)
    a=np.asarray(rgb.get_data())[...,:3].copy()
    assert a.shape==(480,640,3)
    Image.fromarray(a).save(root/'raw.png')
    print('CAPTURED',a.shape,flush=True)
finally:
    app.close()
