# OpenCV left chessboard teaching calibration

Nine training images (486 corners) yielded **0.4673 px training RMS**. Four held-out images yielded **0.2443 px pooled reprojection RMS** over 108 evaluation corners. With the camera model frozen, each held-out pose used the 27 even-parity board corners. The other 27 supplied that image’s score.

| Held-out image | Evaluation corners | RMS (px) |
|---|---:|---:|
| left03.jpg | 27 | 0.2056 |
| left06.jpg | 27 | 0.2248 |
| left09.jpg | 27 | 0.2996 |
| left12.jpg | 27 | 0.2368 |

At 640 × 480, the fitted focal lengths were 536.12 and 535.86 px, with principal point (343.29, 236.94) px. The error measures agreement with detected image corners. Absolute physical accuracy was unmeasured.

Run `python3 -B study.py` from this directory to verify input hashes and print the full results. The recorded run used OpenCV 4.6.0 and NumPy 1.26.4. PLAN.md records the split and scoring rules set before fitting. results.json includes the full camera matrix and distortion coefficients.

The 13 original JPEGs come from the left entries of the preserved stereo_calib.xml. The upstream root LICENSE and per-file hashes are included. The data revision is OpenCV 4.10.0, commit `71d3237a093b60a27601c20e9ee6c3e52154e8b1`. [Pinned upstream sample list](https://github.com/opencv/opencv/blob/71d3237a093b60a27601c20e9ee6c3e52154e8b1/samples/data/stereo_calib.xml)
