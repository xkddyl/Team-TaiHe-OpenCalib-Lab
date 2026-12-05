"""Capture a single room view into a new run directory."""
import sys
from pathlib import Path
from isaacsim import SimulationApp
from PIL import Image
import numpy as np

out = Path(sys.argv[1]).resolve()
out.mkdir(exist_ok=False)
scene = Path(__file__).resolve().parents[1] / "Calibration_Room_Preview.usda"
app = SimulationApp({"headless": False, "renderer": "RaytracedLighting"})
code = 1
try:
    import omni.usd
    import omni.replicator.core as rep
    ctx = omni.usd.get_context()
    assert ctx.open_stage(str(scene))
    app.update()
    while ctx.get_stage_loading_status()[2]:
        app.update()
    product = rep.create.render_product("/World/Cameras/Observation", (1280, 720))
    annotator = rep.AnnotatorRegistry.get_annotator("rgb")
    annotator.attach(product)
    try:
        for _ in range(5):
            rep.orchestrator.step(rt_subframes=4)
        rgb = np.asarray(annotator.get_data())[..., :3].copy()
        assert rgb.shape == (720, 1280, 3) and rgb.std() > 1
        png = out / "Observation.png"
        Image.fromarray(rgb).save(png)
        with Image.open(png) as decoded:
            assert np.array_equal(rgb, np.asarray(decoded))
        print("PNG roundtrip verified", flush=True)
    finally:
        annotator.detach(product)
        product.destroy()
        app.update()
        print("Released annotator and render product", flush=True)
    code = 0
except BaseException:
    import traceback
    traceback.print_exc()
finally:
    # All output is synchronous; this workflow has no Replicator writer queue.
    app.close(wait_for_replicator=False, exit_code=code)
sys.exit(code)
