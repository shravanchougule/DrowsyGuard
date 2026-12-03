"""
DrowsyGuard - Phase 4
Eye Aspect Ratio (EAR), Visual Warning and Audio Alert

Requirements:
    pip install "numpy==1.26.4" "mediapipe==0.10.21" opencv-python pygame

Run:
    python phase4_drowsiness_alert.py

Press Q in the webcam window to quit.

Note:
    EAR is an experimental indicator, not a reliable standalone measure
    of driver alertness. Test while seated safely, never while driving.
"""

import time
from collections import deque

import cv2
import mediapipe as mp
import numpy as np

from alarm import AlarmController


# --------------------------- Configuration ---------------------------

CAMERA_INDEX = 0
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

EAR_THRESHOLD = 0.22          # Starting value; calibrate for your camera/user.
CLOSED_EYE_DURATION = 1.5     # Seconds of continuous low EAR before warning.
SMOOTHING_FRAMES = 5          # Moving-average window.

# Six landmarks per eye, in the order used by the EAR formula:
# P1 = outer/left corner, P2/P3 = upper eyelid,
# P4 = opposite corner, P5/P6 = lower eyelid.
EYE_A = [33, 160, 158, 133, 153, 144]
EYE_B = [362, 385, 387, 263, 373, 380]

WINDOW_NAME = "DrowsyGuard - Phase 4 Drowsiness Detection"
ALARM_COOLDOWN = 2.5


# ------------------------------ Helpers ------------------------------

def euclidean_distance(point_a, point_b):
    """Return the Euclidean distance between two 2D points."""
    return float(np.linalg.norm(
        np.asarray(point_a, dtype=np.float64)
        - np.asarray(point_b, dtype=np.float64)
    ))


def get_eye_points(face_landmarks, indices, frame_width, frame_height):
    """Convert normalized MediaPipe landmarks into pixel coordinates."""
    points = []
    for index in indices:
        landmark = face_landmarks.landmark[index]
        x = int(landmark.x * frame_width)
        y = int(landmark.y * frame_height)
        points.append((x, y))
    return points


def calculate_ear(eye_points):
    """
    Calculate Eye Aspect Ratio for six points ordered as:
    P1, P2, P3, P4, P5, P6.

    EAR = (distance(P2,P6) + distance(P3,P5))
          / (2 * distance(P1,P4))
    """
    horizontal = euclidean_distance(eye_points[0], eye_points[3])
    if horizontal <= 1e-6:
        return 0.0

    vertical_1 = euclidean_distance(eye_points[1], eye_points[5])
    vertical_2 = euclidean_distance(eye_points[2], eye_points[4])

    return (vertical_1 + vertical_2) / (2.0 * horizontal)


def is_drowsiness_detected(average_ear, closed_duration):
    """Return True when EAR is strictly below threshold for long enough.

    This is the same decision rule used by the webcam loop and is exposed
    separately so it can be tested without opening the camera.
    """
    return (
        average_ear < EAR_THRESHOLD
        and closed_duration >= CLOSED_EYE_DURATION
    )


def draw_eye(frame, points, label):
    """Draw the six selected eye landmarks and their connecting outline."""
    for point_number, point in enumerate(points, start=1):
        cv2.circle(frame, point, 3, (0, 255, 255), -1)
        cv2.putText(
            frame,
            f"P{point_number}",
            (point[0] + 4, point[1] - 4),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.35,
            (0, 255, 255),
            1,
            cv2.LINE_AA,
        )

    cv2.polylines(
        frame,
        [np.asarray(points, dtype=np.int32)],
        isClosed=True,
        color=(0, 255, 0),
        thickness=2,
    )

    center_x = sum(point[0] for point in points) // len(points)
    center_y = sum(point[1] for point in points) // len(points)
    cv2.putText(
        frame,
        label,
        (center_x - 25, center_y - 22),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (255, 255, 0),
        1,
        cv2.LINE_AA,
    )


def put_text(frame, text, position, color=(255, 255, 255), scale=0.65):
    """Draw readable anti-aliased text on the video frame."""
    cv2.putText(
        frame,
        text,
        position,
        cv2.FONT_HERSHEY_SIMPLEX,
        scale,
        color,
        2,
        cv2.LINE_AA,
    )


# ------------------------------- Main --------------------------------

def main():
    mp_face_mesh = mp.solutions.face_mesh

    # Use monotonic time so the closure timer is not affected by clock changes.
    eye_closed_start = None
    ear_history = deque(maxlen=SMOOTHING_FRAMES)
    alarm = AlarmController(cooldown_seconds=ALARM_COOLDOWN)

    camera = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_AVFOUNDATION)
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

    if not camera.isOpened():
        print("ERROR: Could not open the webcam.")
        print("Check macOS camera permissions for Terminal or VS Code.")
        alarm.close()
        return

    print("DrowsyGuard Phase 3 started.")
    print("Press Q in the webcam window to exit.")

    try:
        with mp_face_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=1,
            refine_landmarks=False,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5,
        ) as face_mesh:

            while True:
                success, frame = camera.read()
                if not success:
                    print("ERROR: Could not read a webcam frame.")
                    break

                # Mirror the image for a natural webcam preview.
                frame = cv2.flip(frame, 1)
                height, width = frame.shape[:2]

                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                rgb_frame.flags.writeable = False
                results = face_mesh.process(rgb_frame)
                rgb_frame.flags.writeable = True

                status = "NO FACE DETECTED"
                status_color = (0, 0, 255)

                if results.multi_face_landmarks:
                    face_landmarks = results.multi_face_landmarks[0]

                    eye_a_points = get_eye_points(
                        face_landmarks, EYE_A, width, height
                    )
                    eye_b_points = get_eye_points(
                        face_landmarks, EYE_B, width, height
                    )

                    ear_a = calculate_ear(eye_a_points)
                    ear_b = calculate_ear(eye_b_points)
                    raw_average_ear = (ear_a + ear_b) / 2.0

                    ear_history.append(raw_average_ear)
                    average_ear = sum(ear_history) / len(ear_history)

                    draw_eye(frame, eye_a_points, "EYE A")
                    draw_eye(frame, eye_b_points, "EYE B")

                    # Draw MediaPipe eye contour connections.
                    eye_connections = (
                        mp_face_mesh.FACEMESH_LEFT_EYE
                        | mp_face_mesh.FACEMESH_RIGHT_EYE
                    )
                    for start_index, end_index in eye_connections:
                        start = face_landmarks.landmark[start_index]
                        end = face_landmarks.landmark[end_index]
                        start_point = (
                            int(start.x * width), int(start.y * height)
                        )
                        end_point = (
                            int(end.x * width), int(end.y * height)
                        )
                        cv2.line(
                            frame, start_point, end_point, (0, 180, 0), 1
                        )

                    now = time.monotonic()

                    if average_ear < EAR_THRESHOLD:
                        if eye_closed_start is None:
                            eye_closed_start = now

                        closed_duration = now - eye_closed_start

                        if is_drowsiness_detected(average_ear, closed_duration):
                            status = "DROWSINESS ALERT!"
                            status_color = (0, 0, 255)
                            # The controller applies a 2.5-second audio cooldown.
                            alarm.trigger()
                        else:
                            status = "EYES CLOSED"
                            status_color = (0, 165, 255)
                    else:
                        eye_closed_start = None
                        closed_duration = 0.0
                        status = "EYES OPEN"
                        status_color = (0, 255, 0)

                    put_text(frame, f"Eye A EAR: {ear_a:.3f}", (20, 115))
                    put_text(frame, f"Eye B EAR: {ear_b:.3f}", (20, 150))
                    put_text(
                        frame, f"Average EAR: {average_ear:.3f}", (20, 185)
                    )
                    put_text(
                        frame, f"EAR Threshold: {EAR_THRESHOLD:.2f}", (20, 220)
                    )
                    put_text(
                        frame,
                        f"Closed duration: {closed_duration:.2f} s",
                        (20, 255),
                        (0, 165, 255) if eye_closed_start is not None
                        else (255, 255, 255),
                    )

                else:
                    # Do not carry a previous closure across a lost face.
                    eye_closed_start = None
                    ear_history.clear()
                    put_text(
                        frame,
                        "Please position your face in the camera",
                        (20, 115),
                        (0, 0, 255),
                    )

                put_text(
                    frame,
                    "DrowsyGuard - Phase 4",
                    (20, 40),
                    (255, 255, 255),
                    0.8,
                )
                put_text(frame, status, (20, 78), status_color, 0.7)

                cv2.imshow(WINDOW_NAME, frame)

                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

    except KeyboardInterrupt:
        print("\nStopped by user.")

    finally:
        alarm.close()
        camera.release()
        cv2.destroyAllWindows()
        print("DrowsyGuard Phase 4 closed.")


if __name__ == "__main__":
    main()
