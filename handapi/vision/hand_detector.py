import cv2
import mediapipe as mp

drawing_utils = mp.solutions.drawing_utils
hands_module = mp.solutions.hands


def finger_curl_status(hand_landmarks):
    tips = [4, 8, 12, 16, 20]
    pips = [5, 6, 10, 14, 18]

    curl = []

    for tip_id, pip_id in zip(tips, pips):
        tip_y = hand_landmarks.landmark[tip_id].y
        pip_y = hand_landmarks.landmark[pip_id].y

        curled = 1 if tip_y > pip_y else 0
        curl.append(curled)

    return curl


def classify_gesture(curl):
    if all(f == 1 for f in curl):
        return "fist"

    thumb, index, middle, ring, pinky = curl
    if index == 0 and middle == 1 and ring == 1 and pinky == 1:
        return "pointing"

    if all(f == 0 for f in curl):
        return "palm_open"

    return "unknown"


def detect_gesture():
    cap = cv2.VideoCapture(0)

    with hands_module.Hands(
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5,
    ) as hands_detector:

        success, frame = cap.read()
        if not success:
            return {"gesture": "no_frame"}

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands_detector.process(frame_rgb)

        if not results.multi_hand_landmarks:
            return {"gesture": "no_hand"}

        hand = results.multi_hand_landmarks[0]
        curl = finger_curl_status(hand)
        gesture = classify_gesture(curl)

        h, w, _ = frame.shape
        wrist = hand.landmark[0]
        wrist_px = {"x": int(wrist.x * w), "y": int(wrist.y * h)}

        return {
            "gesture": gesture,
            "curl": curl,
            "wrist": wrist_px,
        }
