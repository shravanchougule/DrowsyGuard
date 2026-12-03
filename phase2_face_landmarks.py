"""
DrowsyGuard - Phase 2: Face and Eye Landmark Detection

Uses the MediaPipe Face Mesh legacy Solutions API.
This phase detects facial landmarks and highlights six landmarks
around each eye. EAR calculation and drowsiness alerts are added later.
"""

import sys

import cv2
import mediapipe as mp
import numpy as np


# Six landmarks per eye, ordered around the eye contour.
# These indices are used in the EAR calculation in Phase 3.
EYE_A = [33, 160, 158, 133, 153, 144]
EYE_B = [362, 385, 387, 263, 373, 380]

# Contour colours in OpenCV's BGR format.
EYE_A_COLOR = (0, 255, 255)  # Yellow
EYE_B_COLOR = (255, 200, 0)  # Light blue


def landmark_to_pixel(landmark, frame_width, frame_height):
    """Convert MediaPipe's normalized coordinates to pixel coordinates."""
    x = int(landmark.x * frame_width)
    y = int(landmark.y * frame_height)

    # Keep coordinates inside the image.
    x = max(0, min(x, frame_width - 1))
    y = max(0, min(y, frame_height - 1))
    return (x, y)


def draw_eye_landmarks(frame, face_landmarks, eye_indices, color, label):
    """Draw one eye's six landmark points and connecting contour."""
    height, width = frame.shape[:2]

    points = [
        landmark_to_pixel(face_landmarks.landmark[index], width, height)
        for index in eye_indices
    ]

    contour = np.array(points, dtype=np.int32)
    cv2.polylines(frame, [contour], isClosed=True, color=color, thickness=2)

    for point in points:
        cv2.circle(frame, point, radius=3, color=(255, 255, 255), thickness=-1)
        cv2.circle(frame, point, radius=5, color=color, thickness=1)

    # Place the label above the eye contour.
    label_x = max(10, min(points[0][0], width - 120))
    label_y = max(25, min(point[1] for point in points) - 12)
    cv2.putText(
        frame,
        label,
        (label_x, label_y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        color,
        2,
        cv2.LINE_AA,
    )


def main():
    # Check that the installed MediaPipe package exposes Face Mesh.
    if not hasattr(mp, "solutions") or not hasattr(mp.solutions, "face_mesh"):
        print("Your MediaPipe installation does not expose mp.solutions.face_mesh.")
        print("MediaPipe API/version compatibility needs to be checked.")
        print("Python:", sys.version.split()[0])
        print("MediaPipe:", getattr(mp, "__version__", "unknown"))
        print("Send this message to ChatGPT before changing package versions.")
        return

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("ERROR: Could not open the webcam.")
        print("Check macOS Camera permissions for VS Code or Terminal.")
        return

    print("DrowsyGuard Phase 2 started.")
    print("Look at the camera. Press Q in the video window to quit.")

    try:
        with mp.solutions.face_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5,
        ) as face_mesh:

            while True:
                success, frame = camera.read()

                if not success:
                    print("ERROR: Could not read a frame from the webcam.")
                    break

                # Mirror the image for a natural selfie-style preview.
                frame = cv2.flip(frame, 1)

                # MediaPipe expects RGB input; OpenCV captures BGR.
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                rgb_frame.flags.writeable = False
                results = face_mesh.process(rgb_frame)
                rgb_frame.flags.writeable = True

                if results.multi_face_landmarks:
                    for face_landmarks in results.multi_face_landmarks:
                        draw_eye_landmarks(
                            frame, face_landmarks, EYE_A, EYE_A_COLOR, "EYE A"
                        )
                        draw_eye_landmarks(
                            frame, face_landmarks, EYE_B, EYE_B_COLOR, "EYE B"
                        )

                    status = "FACE DETECTED - EYE LANDMARKS FOUND"
                    status_color = (0, 220, 0)
                else:
                    status = "NO FACE DETECTED - LOOK AT CAMERA"
                    status_color = (0, 165, 255)

                cv2.putText(
                    frame,
                    status,
                    (20, 35),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.65,
                    status_color,
                    2,
                    cv2.LINE_AA,
                )

                cv2.putText(
                    frame,
                    "Phase 2: Face and Eye Landmark Detection | Press Q to quit",
                    (20, frame.shape[0] - 20),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.48,
                    (255, 255, 255),
                    1,
                    cv2.LINE_AA,
                )

                cv2.imshow("DrowsyGuard - Phase 2", frame)

                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

    finally:
        camera.release()
        cv2.destroyAllWindows()
        print("Webcam released. Phase 2 stopped.")


if __name__ == "__main__":
    main()
