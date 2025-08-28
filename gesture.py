import cv2
import mediapipe as mp

# Initialize MediaPipe
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

# Define a simple chatbot response system
def get_response(gesture_name):
    responses = {
        "thumbs_up": "ELSA RAND KI MA KA BHOXDA!",
        "peace": "Peace out!",
        "fist": "Let's go!",
        "open_hand": "Hello!",
    }
    return responses.get(gesture_name, "Gesture not recognized.")

# Dummy gesture recognition based on number of fingers up
def classify_gesture(finger_states):
    if finger_states == [0, 1, 1, 0, 0]:
        return "peace"
    elif finger_states == [0, 0, 0, 0, 0]:
        return "fist"
    elif finger_states == [1, 1, 1, 1, 1]:
        return "open_hand"
    elif finger_states == [1, 0, 0, 0, 0]:
        return "thumbs_up"
    else:
        return "unknown"

def get_finger_states(landmarks):
    # Check which fingers are up: thumb, index, middle, ring, pinky
    finger_states = []
    tips_ids = [4, 8, 12, 16, 20]
    for i, tip_id in enumerate(tips_ids):
        if i == 0:  # Thumb
            finger_states.append(int(landmarks[tip_id].x < landmarks[tip_id - 1].x))
        else:
            finger_states.append(int(landmarks[tip_id].y < landmarks[tip_id - 2].y))
    return finger_states

# Start webcam
cap = cv2.VideoCapture(0)

print("Starting hand gesture chatbot. Press 'q' to exit.")
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        continue

    # Flip and convert frame
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb_frame)
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            finger_states = get_finger_states(hand_landmarks.landmark)
            gesture = classify_gesture(finger_states)
            response = get_response(gesture)

            # Display gesture and response
            cv2.putText(frame, f'Gesture: {gesture}', (10, 30), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
            cv2.putText(frame, f'Response: {response}', (10, 70), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Hand Gesture Chatbot", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
