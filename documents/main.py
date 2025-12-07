import cv2
import mediapipe as mp

# Mediapipe utilities
drawing_utils = mp.solutions.drawing_utils
hands_module = mp.solutions.hands

# Initialize webcam
cap = cv2.VideoCapture(0)


def is_palm_open(curl):
    """
    Palm open gesture:
    All fingers must be open (0)
    """
    return all(f == 0 for f in curl)


def is_pointing(curl):
    """
    Pointing gesture:
    index = open (0)
    middle = curled (1)
    ring = curled (1)
    pinky = curled (1)
    thumb = don't care (0 or 1)
    """
    thumb, index, middle, ring, pinky = curl

    return index == 0 and middle == 1 and ring == 1 and pinky == 1


def finger_curl_status(hand_landmarks):
    """
    Returns list of 0/1 for each finger:
    [thumb, index, middle, ring, pinky]
    1 = curled, 0 = open
    """

    # TIP landmarks
    tips = [4, 8, 12, 16, 20]
    # PIP joints
    pips = [6, 6, 10, 14, 18]

    curl = []

    for tip_id, pip_id in zip(tips, pips):
        tip_y = hand_landmarks.landmark[tip_id].y
        pip_y = hand_landmarks.landmark[pip_id].y

        # finger curled if the tip is lower (greater y value)
        curled = 1 if tip_y > pip_y else 0
        curl.append(curled)

    return curl


with hands_module.Hands(
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5,
) as hands_detector:

    while True:
        success, frame = cap.read()
        if not success:
            continue

        # Convert frame to RGB
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_rgb.flags.writeable = False

        # Process hands
        hand_results = hands_detector.process(frame_rgb)

        frame_rgb.flags.writeable = True

        # Convert back to BGR for OpenCV
        frame_bgr = cv2.cvtColor(frame_rgb, cv2.COLOR_RGB2BGR)

        # Draw hand landmarks
        if hand_results.multi_hand_landmarks:
            for hand_landmarks in hand_results.multi_hand_landmarks:

                # Calculate numeric data
                curl = finger_curl_status(hand_landmarks)
                fist_detected = all(f == 1 for f in curl)
                pointing = is_pointing(curl)
                palm_open = is_palm_open(curl)

                # Print data to terminal
                if fist_detected:
                    # print("Finger curl (thumb → pinky):", curl)
                    print("Fist detected:", fist_detected)
                    # print("-" * 40)
                if pointing:
                    # print("Finger curl (thumb → pinky):", curl)
                    print("Pointing ➡️ :", pointing)
                    # print("-" * 40)
                if palm_open:
                    # print("Finger curl (thumb → pinky):", curl)
                    print("Palm Open 🖐️ :", palm_open)
                    # print("-" * 40)
                else:
                    print("-")

                drawing_utils.draw_landmarks(
                    frame_bgr, hand_landmarks, hands_module.HAND_CONNECTIONS
                )

        # Display the frame
        cv2.imshow("Hand Tracking", frame_bgr)

        # Exit on pressing 'q'
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

# Release resources
cap.release()
cv2.destroyAllWindows()
