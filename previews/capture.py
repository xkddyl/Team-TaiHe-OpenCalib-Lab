from pathlib import Path
import sys

scene = Path(__file__).resolve().parents[1] / "Calibration_Room_Preview.usda"
out = Path(sys.argv[1]).resolve()
out.mkdir(parents=True, exist_ok=False)
import hashlib
print("scene sha256", hashlib.sha256(scene.read_bytes()).hexdigest(), flush=True)
from isaacsim import SimulationApp
app = SimulationApp({"headless": False, "renderer": "RaytracedLighting"})
exit_code = 1
try:
    import omni.usd
    import omni.replicator.core as rep
    from pxr import UsdGeom
    from PIL import Image
    import numpy as np
    ctx = omni.usd.get_context()
    assert ctx.open_stage(str(scene)), scene
    app.update()
    while ctx.get_stage_loading_status()[2]:
        app.update()
    for name in ("Panorama", "Top", "Observation"):
        path = "/World/Cameras/" + name
        assert ctx.get_stage().GetPrimAtPath(path).IsA(UsdGeom.Camera), path
        product = rep.create.render_product(path, (1280, 720))
        rgb = rep.AnnotatorRegistry.get_annotator("rgb")
        rgb.attach(product)
        for _ in range(5):
            rep.orchestrator.step(rt_subframes=4)
        pixels = np.asarray(rgb.get_data())[..., :3].copy()
        assert pixels.shape == (720, 1280, 3) and pixels.std() > 1, name
        Image.fromarray(pixels).save(out / (name + ".png"))
        print(name, pixels.shape, pixels.std(), flush=True)
        rgb.detach(product)
        product.destroy()
    exit_code = 0
except BaseException:
    import traceback
    traceback.print_exc()
finally:
    app.close(wait_for_replicator=False, exit_code=exit_code)
sys.exit(exit_code)
