# Phase 2 – Face and Eye Landmark Detection

## Goal
Capture live webcam frames, detect a face with MediaPipe Face Mesh, and draw six selected landmarks around each eye.

## File
- `phase2_face_landmarks.py` – Phase 2 implementation.

## Run on macOS

Open the project folder in VS Code. In the integrated terminal:

```bash
source venv/bin/activate
python phase2_face_landmarks.py
```

If your virtual environment is already active, do not activate it again.

Press `Q` while the video window is active to stop the program.

## What you should see
- A live mirrored webcam feed.
- `FACE DETECTED - EYE LANDMARKS FOUND` when a face is detected.
- Six highlighted points and a contour around each eye.
- `NO FACE DETECTED - LOOK AT CAMERA` if no face is detected.

## Eye landmark indices

Eye A: `[33, 160, 158, 133, 153, 144]`

Eye B: `[362, 385, 387, 263, 373, 380]`

These six points are ordered around each eye. Phase 3 will use their coordinates to calculate Eye Aspect Ratio (EAR).

## Important notes
- OpenCV reads frames in BGR format; MediaPipe processing uses RGB, so the code converts each frame before processing.
- MediaPipe landmark coordinates are normalized between 0 and 1. The program multiplies them by frame width and height to get pixel coordinates.
- `refine_landmarks=True` requests refined eye/lip landmarks.
- The program does not calculate EAR or classify drowsiness yet.
- This is an educational prototype, not a certified driver-safety system.

## If MediaPipe Face Mesh API is unavailable
The script prints a compatibility message rather than crashing. Share the exact terminal output and the results of:

```bash
python --version
python -m pip show mediapipe
```

Do not randomly uninstall or downgrade packages.
