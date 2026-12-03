"""Verify Python and required Phase 1 packages."""
import sys
import importlib.util

print("DrowsyGuard environment check")
print("Python:", sys.version.split()[0])
print("Executable:", sys.executable)
packages = {"cv2": "OpenCV", "mediapipe": "MediaPipe", "numpy": "NumPy"}
ok = True
for module, label in packages.items():
    found = importlib.util.find_spec(module) is not None
    print(("[FOUND] " if found else "[MISSING] ") + label)
    ok = ok and found
print("Environment check passed." if ok else
      "Missing packages. Run: python -m pip install -r requirements.txt")
