import cv2
import mediapipe as mp
import pyautogui
import time

#  safety first
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.05

# get ur screen size
screen_width, screen_height = pyautogui.size()
# print(f"Screen size: {screen_width}x{screen_height}")

# mediapipe setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(1)
clicking = False
smooth_x = 0
smooth_y = 0
smooth_alpha = 0.3
gesture_start_time = 0
GESTURE_HOLD_TIME = 0.5
SCROLL_SPEED = 10  # Change scroll speed here

while True:
    ret,frame = cap.read()
    if not ret :
        break


    frame = cv2.flip(frame,1)

    rgb_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)


    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame,handLms,mp_hands.HAND_CONNECTIONS)

            ## index finger tip
            index_finger_tip = handLms.landmark[8]
            thumb_tip = handLms.landmark[4]

            # 🚀 RAW POSITION (before smoothing)
            raw_x = index_finger_tip.x * screen_width
            raw_y = (index_finger_tip.y) * screen_height  # FIXED Y-FLIP

            # 🚀 SMOOTHING (NEW MAGIC!)
            smooth_x = smooth_x + smooth_alpha * (raw_x - smooth_x)
            smooth_y = smooth_y + smooth_alpha * (raw_y - smooth_y)

            # mouse_x = int(index_finger_tip.x*screen_width)
            # mouse_y = int((index_finger_tip.y)*screen_height)
            pyautogui.moveTo(int(smooth_x), int(smooth_y))

            ## click when thumb touches index
            dist = ((index_finger_tip.x - thumb_tip.x)**2+(index_finger_tip.y - thumb_tip.y)**2)**0.5

            if dist <0.08 and not clicking:
                pyautogui.click()
                clicking = True
                # cv2.circle(frame,(smooth_x,smooth_y),15,(0,255,0),3)
                # cv2.putText(frame,"CLICK",(smooth_x,smooth_y-20),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),3)
            
            elif dist >=0.08 :
                clicking = False


            # print(f"Index Finger Tip Coordinates: x={index_finger_tip.x}, y={index_finger_tip.y}")



    cv2.imshow("Mouse Pointer Control",frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
         break    



cap.release()
cv2.destroyAllWindows()