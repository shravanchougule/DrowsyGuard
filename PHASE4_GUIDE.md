# DrowsyGuard Phase 4 – integrated with your uploaded Phase 3

## What is included
- `phase4_drowsiness_alert.py`: a copy of your uploaded Phase 3 program with audio alarm integration and Phase 4 labels.
- `alarm.py`: pygame sound controller with a 2.5-second cooldown.
- `assets/alarm.wav`: generated short alert tone.
- `website/phase4-ear-simulator/`: standalone HTML/CSS/JS EAR simulator.

Your uploaded `main.py` is a Phase 1 webcam access test, so it is intentionally not changed.
Your original `phase3_ear_drowsiness.py` is also not changed.

## Install
From your existing project root in VS Code:
```bash
source venv/bin/activate
python -m pip install pygame
```
Add `pygame` to your existing `requirements.txt`; keep all current dependencies and version pins.

## Merge files into your existing project
Copy the contents of this package into `AI-Driver-Drowsiness-Detection-Phase1`.
Merge the `assets` and `website` folders. Do not delete or replace your current files.

Expected additions:
```text
AI-Driver-Drowsiness-Detection-Phase1/
├── assets/
│   └── alarm.wav
├── website/
│   └── phase4-ear-simulator/
│       ├── index.html
│       ├── style.css
│       └── script.js
├── alarm.py
├── phase4_drowsiness_alert.py
└── PHASE4_GUIDE.md
```

## Run the integrated Phase 4 program
```bash
source venv/bin/activate
python phase4_drowsiness_alert.py
```
Press Q in the webcam window to quit.

The original Phase 3 EAR threshold (0.22), closure duration (1.5 seconds),
five-frame smoothing, landmark indices and timer logic are retained. The new
alarm is triggered only after the existing 1.5-second condition is satisfied.
Audio playback has a 2.5-second cooldown. If pygame/audio cannot initialize,
the program prints a warning and visual detection can still run.

## Run the simulator
Open `website/phase4-ear-simulator/index.html` in Chrome or with VS Code Live Server.
The simulator is separate from the webcam program and is not a live camera feed.

## Safety
This is an educational prototype, not certified driver-safety equipment or a
medical diagnostic tool. Test only while stationary; never close your eyes while driving.
