# Teaching calibration protocol

Use every samples/data/leftNN.jpg chessboard view in OpenCV 4.10.0. Hold out IDs divisible by three and train on all remaining IDs. Require detection of all 9 × 6 inner corners in every image and a common image size. Stop on failure. Use a unit square and a five-coefficient pinhole distortion fit with free intrinsics. Square size in physical units is unknown.

For each held-out image, freeze intrinsics and distortion. Fit only the board pose using the 27 corners with even row plus column. Evaluate only the 27 odd-parity corners. Report pooled Euclidean reprojection RMS in pixels and per-image RMS. No reselection, outlier rejection or parameter tuning.
