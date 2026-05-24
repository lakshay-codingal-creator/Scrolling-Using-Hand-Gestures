import cv2
import time
import pyautogui
import mediapipe as mp

# MediaPipe setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils

# Webcam
cap = cv2.VideoCapture(0)

last_scroll = 0
scroll_delay = 1

while True:
    success, img = cap.read()

    if not success:
        break

    img = cv2.flip(img, 1)

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    gesture = "None"

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                img,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            landmarks = hand_landmarks.landmark

            fingers = []

            tips = [8, 12, 16, 20]

            # Check fingers
            for tip in tips:
                if landmarks[tip].y < landmarks[tip - 2].y:
                    fingers.append(1)

            # Thumb
            if landmarks[4].x > landmarks[3].x:
                fingers.append(1)

            # Detect gesture
            if len(fingers) == 5:
                gesture = "Scroll Up"

                if time.time() - last_scroll > scroll_delay:
                    pyautogui.scroll(300)
                    last_scroll = time.time()

            elif len(fingers) == 0:
                gesture = "Scroll Down"

                if time.time() - last_scroll > scroll_delay:
                    pyautogui.scroll(-300)
                    last_scroll = time.time()

            else:
                gesture = "None"

    cv2.putText(
        img,
        f"Gesture: {gesture}",
        (10, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Gesture Scroll", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
