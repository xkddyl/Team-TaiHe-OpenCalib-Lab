"""Import the 12 unchanged board models from an authorized local export."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("archive", type=Path)
args = parser.parse_args()
manifest = json.loads((root / "tools/board-assets.json").read_text())
destination = root / "OpenCalib_Isaac"
if destination.exists() or destination.is_symlink():
    parser.error("OpenCalib_Isaac already exists; choose a clean checkout")
with TemporaryDirectory(dir=root) as scratch, ZipFile(args.archive) as archive:
    names = archive.namelist()
    for name, digest in manifest.items():
        if names.count(name) != 1:
            raise ValueError(f"Missing or ambiguous archive member: {name}")
        data = archive.read(name)
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"Content mismatch: {name}")
        target = Path(scratch) / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    (Path(scratch) / "OpenCalib_Isaac").rename(destination)
print(f"Imported {len(manifest)} verified files.")
