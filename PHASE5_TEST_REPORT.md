# DrowsyGuard – Phase 5 Test Report

> **Status:** Test-plan template. Actual results have intentionally been left blank. Fill them only after running each test on your MacBook. The presence of a test case does not mean it has passed.

## Project configuration under test

- Application: `phase4_drowsiness_alert.py`
- EAR threshold: `0.22` (strict comparison: average EAR `< 0.22`)
- Continuous eye-closure duration: `1.5` seconds (inclusive boundary: `>= 1.5`)
- EAR smoothing window: `5` frames
- Audio cooldown: `2.5` seconds
- Test environment: macOS, Python virtual environment, laptop webcam

## A. Automated unit tests

Run from the project root after installing dependencies:

```bash
python3 -m unittest discover -s tests -v
```

The automated suite checks the actual `calculate_ear`, `euclidean_distance`, and `is_drowsiness_detected` functions in `phase4_drowsiness_alert.py`. The decision function is a small extracted helper used by the webcam loop; it exposes the same threshold-and-duration condition for testing without starting the camera.

| Test ID | Test | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|
| UT01 | Euclidean distance between (0,0) and (3,4) | 5.0 | __________ | __________ |
| UT02 | EAR for symmetric open-eye coordinates | 0.4 | __________ | __________ |
| UT03 | EAR for narrow-eye coordinates | 0.1 | __________ | __________ |
| UT04 | Zero horizontal eye width | 0.0, no division error | __________ | __________ |
| UT05 | EAR above threshold | No drowsiness decision | __________ | __________ |
| UT06 | Low EAR for 1.49 seconds | No drowsiness decision | __________ | __________ |
| UT07 | Low EAR for exactly 1.50 seconds | Drowsiness decision True | __________ | __________ |
| UT08 | Low EAR for 1.80 seconds | Drowsiness decision True | __________ | __________ |
| UT09 | EAR exactly equal to 0.22 | No drowsiness decision | __________ | __________ |

**Automated test run details**

- Date/time: ______________________________
- Python version: _________________________
- Command used: ___________________________
- Tests run: __________
- Passed: __________
- Failed: __________
- Errors/skipped: __________
- Notes: __________________________________

## B. Manual functional tests

| Test ID | Scenario | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|
| FT01 | Start Phase 4 program | Program starts and webcam window appears | __________ | __________ |
| FT02 | Position face in camera | Face/eye landmarks are displayed | __________ | __________ |
| FT03 | Keep eyes open | Status indicates eyes open; no alarm | __________ | __________ |
| FT04 | Perform a normal short blink | No drowsiness alert | __________ | __________ |
| FT05 | Close eyes for less than 1.5 seconds while seated safely | No drowsiness alert | __________ | __________ |
| FT06 | Simulate prolonged closure while stationary and safely supervised | Visual drowsiness warning appears after the configured condition | __________ | __________ |
| FT07 | Reopen eyes | Closure timer resets and open-eye status returns | __________ | __________ |
| FT08 | Confirmed drowsiness condition | Alarm sound plays if audio is available | __________ | __________ |
| FT09 | Repeated alert condition | Audio cooldown prevents rapid repeated playback | __________ | __________ |
| FT10 | Press Q in the webcam window | Camera and OpenCV window close cleanly | __________ | __________ |
| FT11 | Open `website/phase4-ear-simulator/index.html` | Simulator loads in browser | __________ | __________ |
| FT12 | Simulator: EAR 0.30 | Awake status | __________ | __________ |
| FT13 | Simulator: EAR 0.10 and duration 1.5 seconds | Drowsiness status | __________ | __________ |

> Do not deliberately close your eyes while driving. Perform all eye-closure tests while stationary, with the vehicle parked, or use the website simulator.

## C. Error-handling tests

| Test ID | Scenario | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|
| EH01 | Camera permission denied / camera unavailable | Clear camera error; program exits without hanging | __________ | __________ |
| EH02 | Face is outside camera view | No-face message; previous closure timer is cleared | __________ | __________ |
| EH03 | Audio device or Pygame unavailable | Visual detection remains available where possible; warning is logged | __________ | __________ |
| EH04 | Alarm file missing | Audio warning is logged; application does not crash solely due to missing audio | __________ | __________ |

## D. Performance and reliability observations

Record measurements from your actual machine. Do not estimate or invent values.

| Measurement | Method | Observed result |
|---|---|---|
| Average FPS | Observe/measure processing over a sustained interval | __________ |
| Approximate CPU usage | Activity Monitor during the run | __________ |
| Approximate memory use | Activity Monitor during the run | __________ |
| Continuous run duration | Run while stationary and record time | __________ |
| Freezes or crashes | Record count and circumstances | __________ |
| EAR stability | Record a short sample while looking straight ahead | __________ |
| Lighting sensitivity | Compare normal and dim lighting | __________ |

## E. Defects and corrective actions

| Issue ID | Description | Steps to reproduce | Fix / action | Retest result |
|---|---|---|---|---|
| BUG01 | __________ | __________ | __________ | __________ |
| BUG02 | __________ | __________ | __________ | __________ |
| BUG03 | __________ | __________ | __________ | __________ |

## F. Test summary (complete after execution)

- Total tests executed: __________
- Passed: __________
- Failed: __________
- Blocked / not run: __________
- Known limitations: ______________________________________________
- Tested by: __________________________
- Test date: __________________________

**Conclusion:** Write a short conclusion only after entering the actual results above. This report is a template and does not certify the system as safe or production-ready.
