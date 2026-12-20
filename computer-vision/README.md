# Computer Vision (OpenCV)

Classical computer-vision projects built with **OpenCV**: color spaces and masking, binary processing and contours, coin counting and HSV segmentation, a license-plate localization pipeline, filtering/enhancement/denoising, edge detection with the Hough transform, and feature detection/matching. Every notebook is executed end to end with real outputs, fixed seeds, matplotlib display (no GUI windows), and conclusions with limitations.

> **Reproducibility:** no local image files are needed. Images come from the `scikit-image` sample-data bundle (astronaut, coffee, coins, camera, page, chelsea) or are generated programmatically in the notebook — synthetic scenes are labelled as such and carry known ground truth, so counts, IoU and PSNR are measured, not asserted.

> **▶ [Try it live — Vision Lab](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/vision-lab.html):** these techniques (Sobel/Laplacian edges, Otsu & adaptive thresholding, erosion/dilation, HSV `inRange` segmentation, histogram equalization) reimplemented in JavaScript on Canvas, with a draggable before/after wipe and local-only image upload.

## Projects

| Notebook | Task | Data | Key techniques | Result |
|---|---|---|---|---|
| [01-image-fundamentals-and-color-spaces.ipynb](01-image-fundamentals-and-color-spaces.ipynb) | Channels, BGR/RGB/HSV, alpha, bitwise masking, blending, brightness/contrast/gamma | scikit-image astronaut/coffee/chelsea | `split`/`merge`, `cvtColor`, alpha compositing, `bitwise_and`, `addWeighted`, `convertScaleAbs`, LUT | 38.9% strongly saturated pixels (S>120); plain `cv2.add` saturates 37.9% of pixels vs controlled weighted blending |
| [02-binary-processing-and-contours.ipynb](02-binary-processing-and-contours.ipynb) | Thresholding, morphology, contours, connected components, Sudoku grid recovery | scikit-image page + synthetic shapes/grid | Global/Otsu/adaptive threshold, opening/closing, `findContours`, moments, `approxPolyDP`, perspective warp | Adaptive ink coverage 14.62% vs Otsu 36.17% on shaded page; morphology error 1.03% → 0.19% vs ground truth; 10+10 grid lines recovered after warp |
| [03-coin-counting-and-color-segmentation.ipynb](03-coin-counting-and-color-segmentation.ipynb) | Coin counting + HSV color segmentation | Synthetic coin/pepper scenes (ground truth) + real coins/coffee photos | Otsu + opening + components, `SimpleBlobDetector`, dual-range red HSV, IoU scoring | Synthetic coins counted **18/18**; real coins: 24 contours vs 22 blobs (touching coins, reported openly); cup mask 3.75% of photo; pepper IoU **1.000** per color vs ground truth |
| [04-license-plate-detection.ipynb](04-license-plate-detection.ipynb) | End-to-end plate localization + character segmentation | Synthetic street scene with distractors (labelled, ground-truth bbox) | Canny, horizontal closing, aspect-ratio/area/width filtering, edge-density ranking, adaptive threshold | 8 contours → 1 candidate; plate **IoU 0.823** vs ground truth; 8 character-sized components segmented (OCR-ready) |
| [05-filtering-enhancement-and-denoising.ipynb](05-filtering-enhancement-and-denoising.ipynb) | Blur family, sharpening, equalization/CLAHE, denoising benchmark | scikit-image astronaut/camera + synthetic noise (ground truth) | Box/Gaussian/median/bilateral, unsharp mask, `equalizeHist`, CLAHE, NL-means, PSNR | Bilateral keeps sharpness 795 vs box 9 (Laplacian var); Gaussian-noise PSNR: NL-means **28.55 dB** best; salt-and-pepper: median **27.90 dB** best |
| [06-edge-detection-and-hough-transform.ipynb](06-edge-detection-and-hough-transform.ipynb) | Sobel/Laplacian, Canny, Hough lines and circles | scikit-image camera/coins + synthetic lane scene | Gradient magnitude, Canny hysteresis, `HoughLinesP`, `HoughCircles` | Canny edge density 15.44% → 10.43% across thresholds; 13 lane segments in 2 true angle clusters; 21 coin circles at param2=30 (9 at 40, 2 at 50) |
| [07-feature-detection-and-matching.ipynb](07-feature-detection-and-matching.ipynb) | Corners, ORB/SIFT keypoints, matching + RANSAC homography, template matching | scikit-image astronaut + known geometric transform | Shi-Tomasi, Harris, ORB, SIFT, BFMatcher cross-check, `findHomography`, `matchTemplate` | 582 matches, 543 good, **98.3% RANSAC inliers**; recovered rotation −24.9° / scale 0.85 (applied −25°/0.85); template peak 1.000 at exact location, 0 px error even with noise |

## Notes

- The author's original practice notebooks (color spaces, drawing/Persian text, mouse/trackbar/webcam interaction, binary processing with plate/Sudoku examples, coin counting) were consolidated into notebooks 01–04; webcam/GUI interaction was intentionally dropped for reproducibility, and notebooks 05–07 extend coverage to filtering, edges/Hough and feature matching.
- Haar-cascade face detection is not included: the cascade classifier is not available in the OpenCV 5.x headless build used here, and results are never faked.
- Synthetic scenes are used where ground truth makes evaluation exact (coin count, plate IoU, denoising PSNR, pepper IoU); real photographs are used wherever the task allows, with method disagreements reported instead of hidden.

## Run

```bash
pip install -r requirements.txt
jupyter notebook
```

All seven notebooks run on CPU in seconds; sample images ship with `scikit-image`, so no downloads or local datasets are required.
