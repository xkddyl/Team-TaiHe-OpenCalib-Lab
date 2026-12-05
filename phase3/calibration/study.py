"""Run with python3 -B study.py. All pixel errors are Euclidean distances."""
import hashlib
import json
from pathlib import Path

import cv2 as cv
import numpy as np

ROOT = Path(__file__).resolve().parent


def rms(errors):
    return float(np.sqrt(np.mean(np.square(errors))))


def main():
    manifest = json.loads((ROOT / "provenance.json").read_text())
    rows, cols = np.indices((6, 9))
    board = np.float32(np.column_stack((cols.ravel(), rows.ravel(), np.zeros(54))))
    pose = (rows + cols).ravel() % 2 == 0
    train, holdout = {}, {}
    size = None
    for filename, digest in manifest["sha256"].items():
        path = ROOT / filename
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Checksum mismatch: {filename}")
        if path.suffix != ".jpg":
            continue
        gray = cv.imread(str(path), cv.IMREAD_GRAYSCALE)
        if gray is None or (size and size != gray.shape[::-1]):
            raise ValueError(f"Image read or size mismatch: {filename}")
        size = gray.shape[::-1]
        found, corners = cv.findChessboardCorners(gray, (9, 6))
        if not found:
            raise ValueError(f"Board detection failed: {filename}")
        cv.cornerSubPix(gray, corners, (11, 11), (-1, -1),
                        (cv.TERM_CRITERIA_EPS + cv.TERM_CRITERIA_MAX_ITER, 30, 0.001))
        group = holdout if int(path.stem[4:]) % 3 == 0 else train
        group[path.name] = corners.reshape(-1, 2)

    fit, camera, dist, _, _ = cv.calibrateCamera(
        [board] * len(train), list(train.values()), size, None, None)
    pooled, per_view = [], {}
    for name, corners in holdout.items():
        ok, rot, trans = cv.solvePnP(board[pose], corners[pose], camera, dist,
                                     flags=cv.SOLVEPNP_ITERATIVE)
        if not ok:
            raise ValueError(f"Pose fit failed: {name}")
        predicted, _ = cv.projectPoints(board[~pose], rot, trans, camera, dist)
        errors = np.linalg.norm(predicted.reshape(-1, 2) - corners[~pose], axis=1)
        pooled.extend(errors.tolist())
        per_view[name] = rms(errors)

    print(json.dumps(dict(opencv=cv.__version__, numpy=np.__version__, size_px=size,
                          train=list(train), train_corners=len(train)*54,
                          train_rms_px=fit, camera_matrix=camera.tolist(),
                          distortion_k1_k2_p1_p2_k3=dist.ravel().tolist(),
                          holdout_pose_corners_per_view=int(pose.sum()),
                          holdout_evaluation_corners=len(pooled),
                          holdout_rms_px=rms(pooled), per_view_rms_px=per_view), indent=2))


if __name__ == "__main__":
    main()
