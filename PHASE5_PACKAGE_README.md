# Phase 5 package installation notes

This ZIP contains three requested deliverables plus an updated Phase 4 source file required to expose the drowsiness decision rule for direct unit testing:

- `tests/test_ear.py`
- `PHASE5_TEST_REPORT.md`
- `README.md`
- `phase4_drowsiness_alert.py` (updated helper-based version)

## Add to your existing project

1. Make a backup copy of your current `phase4_drowsiness_alert.py`.
2. Extract this ZIP.
3. Copy `tests/`, `PHASE5_TEST_REPORT.md`, and `README.md` into your project root. If you already have a README, compare/merge it rather than overwriting useful project-specific content.
4. Replace `phase4_drowsiness_alert.py` with the included updated version only after making the backup. The only logic change is extracting the existing threshold-and-duration decision into `is_drowsiness_detected()` and calling that helper from the webcam loop.
5. Keep your existing `alarm.py`, `assets/alarm.wav`, website files, Phase 1–3 files, and `requirements.txt`.
6. Activate your existing environment and run the tests:

```bash
source venv/bin/activate
python3 -m unittest discover -s tests -v
```

If dependencies are missing, install the project's requirements and `pygame` first. The tests import the Phase 4 module, so OpenCV, MediaPipe, and NumPy must be available. They do not start a webcam or sound playback.

The test report is a blank template. Enter actual observations and pass/fail outcomes only after testing on your machine.
