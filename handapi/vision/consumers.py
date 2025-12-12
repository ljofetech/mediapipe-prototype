import base64
import cv2
import numpy as np
import mediapipe as mp
import json

from channels.generic.websocket import AsyncWebsocketConsumer

hands = mp.solutions.hands.Hands(
    min_detection_confidence=0.5, min_tracking_confidence=0.5
)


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


class GestureConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        await self.accept()

    async def receive(self, text_data=None, bytes_data=None):
        data = json.loads(text_data)
        image_b64 = data["frame"].split(",")[1]

        # decode frame
        img_bytes = base64.b64decode(image_b64)
        np_arr = np.frombuffer(img_bytes, np.uint8)
        frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        results = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

        if not results.multi_hand_landmarks:
            await self.send(json.dumps({"gesture": "no_hand"}))
            return

        hand = results.multi_hand_landmarks[0]
        curl = finger_curl_status(hand)
        gesture = classify_gesture(curl)

        h, w, _ = frame.shape
        wrist = hand.landmark[0]
        wrist_px = {"x": int(wrist.x * w), "y": int(wrist.y * h)}

        await self.send(
            json.dumps(
                {
                    "gesture": gesture,
                    "curl": curl,
                    "wrist": wrist_px,
                }
            )
        )
