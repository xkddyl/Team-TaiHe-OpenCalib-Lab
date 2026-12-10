#!/usr/bin/env python3
"""Import a pinned RM2027 V0.1 portable USD model into OpenCalib-Lab.

Copies the full archive in a new local asset directory; never rewrites the source
model or the room. Only stdlib is needed for import; pxr is optional for checking.
"""
import argparse
import hashlib
import json
import stat
import tempfile
import zipfile
from pathlib import Path

EXPECTED_ZIP_SHA256 = "2e7d011323159838395d2651a6ac1064a7e25212cd5fcae2a9108188f547d29d"
ARCHIVE_ROOT = "RM2027_SENTRY_V0.1_PORTABLE"
ENTRY = ARCHIVE_ROOT + "/Sentry_V0.1_Complete.usda"

def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archive", type=Path, help="Full portable ZIP from the Ubuntu host")
    ap.add_argument("--lab-dir", type=Path, default=Path(__file__).resolve().parents[1])
    args = ap.parse_args()
    lab = args.lab_dir.expanduser().resolve()
    archive = args.archive.expanduser().resolve()
    dest_parent = lab / "assets" / "rm2027_v01"
    dest = dest_parent / ARCHIVE_ROOT
    if not (lab / "Calibration_Room_Preview.usda").is_file():
        ap.error("Not an OpenCalib-Lab checkout: room entry missing")
    if not archive.is_file():
        ap.error("Model ZIP missing: " + str(archive))
    actual_digest = sha256(archive)
    if actual_digest != EXPECTED_ZIP_SHA256:
        ap.error("Portable ZIP SHA256 mismatch: " + actual_digest)
    if dest.exists() or dest.is_symlink():
        ap.error("Target already exists; refusing overwrite: " + str(dest))
    dest_parent.mkdir(parents=True, exist_ok=True)
    records = []
    with tempfile.TemporaryDirectory(prefix=".rm2027_import_", dir=str(dest_parent)) as temp:
        temp_root = Path(temp)
        seen = set()
        with zipfile.ZipFile(archive) as zf:
            members = zf.infolist()
            if zf.testzip() is not None:
                ap.error("ZIP CRC test failed")
            if not members or sum(m.file_size for m in members) > 1024 * 1024 * 1024:
                ap.error("Unexpected archive size")
            for member in members:
                name = member.filename
                parts = Path(name).parts
                if (not parts or parts[0] != ARCHIVE_ROOT
                    or Path(name).is_absolute() or ".." in parts
                    or "\\" in name or (member.external_attr >> 16) & stat.S_IFMT == stat.S_IFLNK):
                    ap.error("Unsafe archive member: " + name)
                if name in seen:
                    ap.error("Duplicate archive member: " + name)
                seen.add(name)
                if member.is_dir():
                    continue
                if member.file_size > 256 * 1024 * 1024:
                    ap.error("Excessively large archive member: " + name)
                output = temp_root.joinpath(*parts)
                output.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(member) as source, output.open("wb") as target:
                    import shutil
                    shutil.copyfileobj(source, target)
                records.append({"path": name, "bytes": member.file_size,
                                "sha256": sha256(output)})
        if ENTRY not in {record["path"] for record in records}:
            ap.error("Archive lacks expected root entry: " + ENTRY)
        if len(records) != 43:
            ap.error("Expected 43 files in portable ZIP, found " + str(len(records)))
        (temp_root / ARCHIVE_ROOT).rename(dest)

    manifest = {"source_zip_sha256": actual_digest, "source_zip_name": archive.name,
                "asset_root": str(dest), "scene_entry": str(dest / "Sentry_V0.1_Complete.usda"),
                "files": records,
                "visual_model_scale_note": "Camera/lens exterior scaled to 61%; NOT a manufacturing dimension."}
    (dest_parent / "IMPORT_PROVENANCE.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("IMPORT_OK", dest)
    print("SCENE", lab / "Calibration_Room_RM2027_V0.1.usda")
    print("MODEL", dest / "Sentry_V0.1_Complete.usda")
    print("FILES", len(records))
    try:
        from pxr import Usd
    except ImportError:
        print("USD_COMPOSITION_NOT_RUN: pxr unavailable in this Python")
        return
    stage = Usd.Stage.Open(str(dest / "Sentry_V0.1_Complete.usda"))
    if stage is None:
        raise RuntimeError("Model stage failed to open")
    errors = list(stage.GetCompositionErrors())
    if errors:
        raise RuntimeError("Model composition errors: " + repr(errors))
    print("MODEL_USD_COMPOSITION_OK")
    lab_stage = Usd.Stage.Open(str(lab / "Calibration_Room_RM2027_V0.1.usda"))
    if lab_stage is None:
        raise RuntimeError("Lab scene did not open")
    lab_errors = list(lab_stage.GetCompositionErrors())
    if lab_errors:
        print("LAB_COMPOSITION_WARN: ensure OpenCalib_Isaac boards were imported:", len(lab_errors))
    else:
        print("LAB_USD_COMPOSITION_OK")
    print("NOTE: GUI scene, sensor output and real calibration are NOT tested")

if __name__ == "__main__":
    main()
