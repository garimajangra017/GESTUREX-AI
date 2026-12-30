import cv2
import mediapipe as mp

class HandTracker:
    def __init__(self, max_hands=2, detection_confidence=.65, tracking_confidence=.60):
        self.mp_hands = mp.solutions.hands
        self.drawer = mp.solutions.drawing_utils
        self.model = self.mp_hands.Hands(static_image_mode=False, max_num_hands=max_hands,
            min_detection_confidence=detection_confidence, min_tracking_confidence=tracking_confidence)

    def process(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.model.process(rgb)
        hands = []
        if result.multi_hand_landmarks:
            handed = result.multi_handedness or []
            for i, hand in enumerate(result.multi_hand_landmarks):
                self.drawer.draw_landmarks(frame, hand, self.mp_hands.HAND_CONNECTIONS)
                label = handed[i].classification[0].label if i < len(handed) else "Unknown"
                hands.append({"landmarks":[(p.x,p.y,p.z) for p in hand.landmark],"label":label})
        return frame, hands

    def close(self):
        self.model.close()
