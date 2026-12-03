"""Phase 1: OpenCV webcam access test. Detection logic comes in later phases."""
import cv2

def main():
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        print("Could not open webcam. Check macOS Camera permissions for VS Code/Terminal.")
        return
    print("Webcam opened. Press Q in the camera window to quit.")
    while True:
        ok, frame = camera.read()
        if not ok:
            print("Could not read a webcam frame.")
            break
        cv2.imshow("DrowsyGuard - Webcam Test", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    camera.release()
    cv2.destroyAllWindows()
    print("Camera released.")

if __name__ == "__main__":
    main()
