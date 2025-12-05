import cv2
import mediapipe as mp

# Mediapipe utilities
drawing_utils = mp.solutions.drawing_utils
hands_module = mp.solutions.hands

# Initialize webcam
cap = cv2.VideoCapture(0)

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
