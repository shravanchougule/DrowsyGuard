# DrowsyGuard – AI Driver Drowsiness Detection System

DrowsyGuard is an educational computer-vision prototype that estimates eye openness from webcam images using facial landmarks and the Eye Aspect Ratio (EAR). It displays a warning when the measured EAR remains below a configured threshold for a configured duration. Phase 4 adds an audio alert and a browser-based EAR simulator.

> **Safety note:** This is a student prototype, not certified vehicle-safety equipment or a medical diagnostic tool. EAR can be affected by camera placement, lighting, glasses, face angle, landmark errors, and individual differences. Never test by closing your eyes while driving. Test only while stationary in a safe environment.

## Features

- Webcam capture and frame processing with OpenCV.
- Face and eye landmark detection with MediaPipe Face Mesh.
- Left-eye, right-eye, and average EAR calculation.
- Five-frame moving-average smoothing.
- Configurable eye-closure threshold and duration.
- Visual drowsiness warning.
- Optional Pygame audio alarm with a cooldown.
- Browser-based EAR simulator (separate from the live webcam program).

## Project structure

```text
AI-Driver-Drowsiness-Detection-Phase1/
├── assets/
│   └── alarm.wav
├── tests/
│   ├── __init__.py
│   └── test_ear.py
├── website/
│   └── phase4-ear-simulator/
│       ├── index.html
│       ├── style.css
│       └── script.js
├── phase2_face_landmarks.py
├── phase3_ear_drowsiness.py
├── phase4_drowsiness_alert.py
├── alarm.py
├── PHASE2_GUIDE.md
├── PHASE4_GUIDE.md
├── PHASE5_TEST_REPORT.md
├── README.md
├── requirements.txt
└── .gitignore
```

Keep your existing Phase 1–4 files. The Phase 5 package adds the test suite and test report and supplies an updated Phase 4 file with a separately testable decision helper. If your current `phase4_drowsiness_alert.py` is already present, back it up before using the updated file from this package. The helper is called by the webcam loop and preserves the existing decision rule.

## Requirements

The Phase 3 source header specifies:

- Python
- `numpy==1.26.4`
- `mediapipe==0.10.21`
- `opencv-python`

Phase 4 additionally uses:

- `pygame` (audio alert; the app can continue without audio if initialization fails, as handled by `alarm.py`)

Use the project's existing `requirements.txt` as the primary dependency list. Add `pygame` if it is not already listed; do not remove existing dependencies or version pins.

## Setup on macOS (VS Code terminal)

From the project root:

```bash
python3 -m venv venv
source venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install "numpy==1.26.4" "mediapipe==0.10.21" opencv-python pygame
```

If you already have a working `venv`, activate it instead of recreating it. MediaPipe support depends on the Python version and platform; if installation fails, check the supported Python versions for the MediaPipe release before changing your environment.

Check the interpreter and packages:

```bash
which python3
python3 --version
python3 -m pip show numpy mediapipe opencv-python pygame
```

The interpreter path should point inside the project's `venv` directory.

## Run the Phase 4 application

With the virtual environment activated, run:

```bash
python3 phase4_drowsiness_alert.py
```

Allow camera access to Terminal or VS Code in macOS privacy settings if prompted. Press `Q` while the OpenCV camera window is active to quit.

The application uses the existing Phase 3 configuration:

- EAR threshold: `0.22`
- Continuous closure duration: `1.5` seconds
- EAR smoothing window: `5` frames
- Phase 4 alarm cooldown: `2.5` seconds

These are initial project settings, not universal values. Calibration and testing are required for different users and camera conditions.

## EAR formula

For six eye landmarks ordered as P1, P2, P3, P4, P5, P6:

```text
EAR = (distance(P2, P6) + distance(P3, P5))
      / (2 * distance(P1, P4))
```

The Euclidean distance between two points is:

```text
distance = sqrt((x2 - x1)^2 + (y2 - y1)^2)
```

In this project's decision rule, a drowsiness condition is reached when:

```text
average_EAR < 0.22 AND closed_duration >= 1.5 seconds
```

The EAR comparison is strictly less than `0.22`; the duration comparison includes exactly `1.5` seconds. A normal short blink should not meet the duration condition. When the face is not detected, the current Phase 3/4 logic clears the eye-closure timer and EAR history.

## Open the EAR simulator

Open this file in a browser, or use VS Code Live Server:

```text
website/phase4-ear-simulator/index.html
```

The simulator is a standalone demonstration of the threshold-and-duration rule. It does not connect to the webcam or communicate with the Python process.

## Run automated tests

From the project root, with the virtual environment activated and dependencies installed:

```bash
python3 -m unittest discover -s tests -v
```

The tests exercise the actual EAR calculation and the extracted `is_drowsiness_detected()` helper in `phase4_drowsiness_alert.py`. They do not open the webcam or play audio. Review `PHASE5_TEST_REPORT.md` for manual tests and fields to record actual results.

**Important:** Test files are supplied as implementation assets; they are not evidence that tests have been run or passed. Record the real output from your own MacBook in the test report.

## Hardware and software

- Mac or Windows/Linux computer capable of running the selected Python dependencies.
- Built-in or external webcam.
- Microphone is not required.
- Speakers/headphones for testing the optional audio alert.
- Python, OpenCV, MediaPipe, NumPy, Pygame, and a browser for the simulator.

## Limitations

- EAR is a proxy for eye openness, not a definitive measurement of sleepiness.
- Landmark detection can fail with poor lighting, occlusion, glasses, face rotation, or camera movement.
- A fixed threshold may not suit every person or camera setup.
- The prototype does not establish road-safety effectiveness or clinical validity.
- The browser simulator is not a live camera interface.
- Performance depends on the computer, camera, dependency versions, and frame resolution.

## Future scope

- Calibrate thresholds for individual users and camera positions.
- Evaluate additional cues such as yawning or head pose.
- Add structured event logging and a results dashboard.
- Measure performance on a documented range of devices and lighting conditions.
- Consider a backend/frontend connection only if a browser-based live interface is required.

## Phase-wise files

- `main.py`: initial webcam access test (if retained in your repository).
- `phase2_face_landmarks.py`: Phase 2 face/landmark experiment.
- `phase3_ear_drowsiness.py`: original Phase 3 EAR implementation.
- `phase4_drowsiness_alert.py`: Phase 4 detection with visual/audio alerts and testable decision helper.

## License and attribution

Add the license and any required asset/library attributions appropriate to your submission before public distribution.
