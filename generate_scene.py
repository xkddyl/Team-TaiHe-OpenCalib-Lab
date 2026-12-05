"""Build the enclosed calibration room with standalone OpenUSD."""
from pathlib import Path
import os

from pxr import Gf, Usd, UsdGeom, UsdLux, UsdUtils

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "OpenCalib_Isaac" / "assets"
OUTPUT = ROOT / "Calibration_Room_Preview.usda"

# Each wall faces the observation aisle. Positions and board dimensions are metres.
WALLS = [
    ([(x, 3.6) for x in (-5.3, -2.4, 1.4, 5.1)], -90,
     ["intrinsic_50", "factory_chess_pdf", "factory_chess_hvp", "intrinsic_100"]),
    ([(-6.4, y) for y in (2, 0, -2, -4)], 0,
     ["distortion_harp", "factory_vertical", "factory_circle", "factory_april"]),
    ([(6.4, y) for y in (2, 0, -2, -4)], 180,
     ["factory_aruco", "factory_five_hole", "joint_four_hole", "surround_aruco"]),
]


def build():
    stage = Usd.Stage.CreateInMemory()
    stage.SetDefaultPrim(UsdGeom.Xform.Define(stage, "/World").GetPrim())
    UsdGeom.SetStageMetersPerUnit(stage, 1)
    UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
    UsdGeom.Xform.Define(stage, "/World/Room")
    for name, center, dimensions in [
        ("Floor", (0, -1, -0.08), (15, 11, 0.16)),
        ("Back", (0, 4.45, 4), (15, 0.1, 8)),
        ("Front", (0, -6.45, 4), (15, 0.1, 8)),
        ("Roof", (0, -1, 8.08), (15, 11, 0.16)),
        ("Left", (-7.45, -1, 4), (0.1, 11, 8)),
        ("Right", (7.45, -1, 4), (0.1, 11, 8)),
    ]:
        cube = UsdGeom.Cube.Define(stage, "/World/Room/" + name)
        cube.CreateSizeAttr(1)
        cube.AddTranslateOp().Set(center)
        cube.AddScaleOp().Set(dimensions)
        cube.CreateDisplayColorAttr([(0.18, 0.20, 0.23) if name == "Floor" else (0.55, 0.57, 0.60)])

    UsdGeom.Xform.Define(stage, "/World/Boards")
    for positions, angle, names in WALLS:
        for (x, y), name in zip(positions, names, strict=True):
            asset = ASSETS / name / (name + ".usdc")
            if not asset.is_file():
                raise FileNotFoundError(asset)
            mount = UsdGeom.Xform.Define(stage, "/World/Boards/" + name)
            mount.AddTranslateOp().Set((x, y, 0))
            mount.AddRotateZOp().Set(angle)
            # Keep asset-local transforms and texture resolution on the referenced child.
            child = stage.DefinePrim(mount.GetPath().AppendChild("Target"))
            child.GetReferences().AddReference(str(asset))

    UsdGeom.Scope.Define(stage, "/World/Lights")
    for index, (x, y) in enumerate([(-3, -3), (3, -3), (-3, 1), (3, 1)], 1):
        light = UsdLux.RectLight.Define(stage, f"/World/Lights/Panel{index}")
        light.CreateWidthAttr(2)
        light.CreateHeightAttr(1)
        light.CreateIntensityAttr(85000)
        light.AddTranslateOp().Set((x, y, 7.8))

    UsdGeom.Xform.Define(stage, "/World/Cameras")
    for name, eye, target, up, focal in [
        ("Panorama", (0, -6, 4.8), (0, 0, 1), (0, 0, 1), 10),
        ("Top", (0, -1, 7.5), (0, -1, 0), (0, 1, 0), 11),
        ("Observation", (-5.3, 0, 1.25), (-5.3, 3.6, 1.25), (0, 0, 1), 32),
    ]:
        camera = UsdGeom.Camera.Define(stage, "/World/Cameras/" + name)
        camera.CreateFocalLengthAttr(focal)
        camera.CreateHorizontalApertureAttr(36)
        camera.CreateVerticalApertureAttr(24)
        camera.AddTransformOp().Set(Gf.Matrix4d().SetLookAt(eye, target, up).GetInverse())

    layer = stage.GetRootLayer()
    layer.customLayerData = {"camera": "/World/Cameras/Panorama"}
    UsdUtils.ModifyAssetPaths(layer, lambda path: os.path.relpath(path, ROOT))
    layer.Export(str(OUTPUT))


if __name__ == "__main__":
    build()
