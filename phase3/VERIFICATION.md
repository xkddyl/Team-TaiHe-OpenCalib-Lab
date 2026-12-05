# Phase 3 independent verification

Both final Observation captures have clean exit receipts and reproduce the preview framing. The public-data calibration result reproduces offline. Verification used the saved capture files and CPU calibration only.

## Final captures

The 2026-12-05 receipts in UTC+08 record run1 from 16:42:51 to 16:43:04 and run2 from 16:43:04 to 16:43:15, each with exit code 0. Both logs report decoded PNG round-trip verification, release of the annotator and render product, and application shutdown with warnings. The earlier diagnostic/run1 receipt records exit 124 despite producing a PNG. It is excluded from the two successes.

All three RGB images decode to 1280 × 720. Side-by-side inspection shows the full central checkerboard, its supports, and matching peripheral targets. Comparison below uses decoded RGB intensities on the 0–255 scale. A pixel counts as changed when any channel differs.

| Pair | Changed pixels of 921,600 | Mean absolute channel difference | Channel RMS difference |
|---|---:|---:|---:|
| Existing preview / run1 | 434,175 | 0.495652 | 1.717019 |
| Existing preview / run2 | 436,454 | 0.506592 | 1.811101 |
| run1 / run2 | 341,566 | 0.261902 | 0.908776 |

## Phase 2 preservation

All nine SHA-256 entries in phase2/verifier.txt still match, including raw.png and overlay.png. Recomputed the five centers directly from raw.png using the stored evaluator’s RGB mask and 4-connected components, then computed Euclidean distances against reference coordinates. Stored A–E errors reproduce to 1e-12 px: 0.110596, 0.151839, 0.558534, 0.150587 and 0.039223 px (rounded). The independent mask in the earlier receipt gave 0.423 px maximum. Both methods satisfy the 2 px criterion. The prior receipt omitted an errors.json digest, so its historical byte identity is unverified; its numerical contents match. Its SHA-256 at the start of this review was db59a1033a714bbae549f3b25436b71d8447e7ee9f9970e9c6aa4b92b1ad1996.

## Public-data calibration

Independently fetched the 13 left JPEGs from the public OpenCV 4.10.0 tag and compared every file byte-for-byte with calibration/images. The upstream stereo_calib.xml also matched. The peeled tag is 71d3237a093b60a27601c20e9ee6c3e52154e8b1. Runtime OpenCV was 4.6.0. [Public calibration data](https://github.com/opencv/opencv/tree/71d3237a093b60a27601c20e9ee6c3e52154e8b1/samples/data)

An independent fit on the separately downloaded 640 × 480 images detected all 54 corners per view. Nine training images contributed 486 corners. Training RMS was 0.467347228 px. Fitted fx, fy, cx, cy were 536.124598, 535.855038, 343.293797 and 236.944383 px. Distortion coefficients k1, k2, p1, p2, k3 were −0.24262131, −0.25977858, 0.00233375, −0.00070731 and 0.84316037.

For each held-out image, the independent check fitted pose on 27 even-parity corners and scored the complementary 27. It projected points using the explicit radial and tangential equations in double precision. The saved study uses OpenCV projectPoints on float32 object points. Pooled RMS is the square root of the mean squared Euclidean residual over all 108 evaluation corners.

| Held-out view | Independent RMS, px | Stored RMS, px |
|---|---:|---:|
| left03 | 0.205621 | 0.205619 |
| left06 | 0.224821 | 0.224819 |
| left09 | 0.299604 | 0.299602 |
| left12 | 0.236783 | 0.236785 |
| Pooled | 0.244261 | 0.244260 |

The independent pooled difference is 0.000001053 px. A separate exact rerun from phase3 using `python3 -B calibration/study.py | cmp - calibration/results.json` also matched byte-for-byte. These residuals evaluate public chessboard imagery with unit board spacing. They do not establish metric scale or intrinsics for an installed camera.

