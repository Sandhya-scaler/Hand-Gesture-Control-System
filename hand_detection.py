import cv2
import mediapipe as mp
import pyautogui
import time

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.1


gesture_start_time = 0
GESTURE_HOLD_TIME = 0.3  # 1 second hold required


mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils


cap = cv2.VideoCapture(1)
## increase its cap area
cap.set(3,1280)


while True :
    ret,frame = cap.read()
    frame = cv2.flip(frame,1)

    imgRGB = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

    results = hands.process(imgRGB)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            wrist = handLms.landmark[0]
            middle_finger_tip = handLms.landmark[12]
            # Get ALL 5 finger tips
            thumb_tip = handLms.landmark[4]      # thumb
            index_tip = handLms.landmark[8]      # index
            middle_tip = handLms.landmark[12]    # middle  
            ring_tip = handLms.landmark[16]      # ring
            pinky_tip = handLms.landmark[20]   
            
            thres = handLms.landmark[9]  # pinky

              


            
                      

            

            


            diff = middle_finger_tip.y - wrist.y

            if diff < -0.03:          # finger clearly above wrist
              status_text = "HAND UP"
              
              color = (0, 255, 0)
            elif abs(diff) <= 0.03:   # almost same height
              status_text = "HAND LEVEL"
              color = (255, 0, 0)
            else:                     # finger clearly below wrist
              status_text = "HAND DOWN"
              color = (0, 0, 255)


            # horizontal status
            if wrist.x <0.33:
               horizontal_text = "left side"
               horizontal_color = (255,255,0)
            elif wrist.x >0.66:
                horizontal_text = "right side"
                horizontal_color = (0,255,255)
            else:
               horizontal_text  = "center"
               horizontal_color = (255,255,255)  



            finger_count = 0
            if "HAND UP" in status_text:
                 # count fingers up
               

                if thumb_tip.y < thres.y:
                    finger_count+= 1
                if  index_tip.y <thres.y:
                    finger_count+= 1
                if middle_tip.y <thres.y:
                    finger_count+= 1
                if ring_tip.y < thres.y:
                    finger_count+= 1
                if pinky_tip.y < thres.y:
                    finger_count+= 1 
                    
            elif "HAND DOWN" in status_text:
                    # count fingers down
                    if thumb_tip.y > thres.y:
                        finger_count+= 1
                    if  index_tip.y >thres.y:
                        finger_count+= 1
                    if middle_tip.y >thres.y:
                        finger_count+= 1
                    if ring_tip.y > thres.y:
                        finger_count+= 1
                    if pinky_tip.y > thres.y:
                        finger_count+= 1



            ## gesture command combining vertical and horizontal positions
            if status_text == "HAND UP" and horizontal_text == "right side":
                command = "COMMAND : NEXT"
            elif status_text == "HAND UP" and horizontal_text == "left side":
                command = "COMMAND : PREV"
            else:
               command = "COMMAND : NONE" 

            

            ## gesture control
            gesture_text = "NO GESTURE"
            hold_progress = 0.0
            # Thumb status (while fist - finger_count <= 1)
            thumb_up = thumb_tip.y< wrist.y

            thumb_down = thumb_tip.y> wrist.y

            
            NEXT_SLIDE = (finger_count ==2 and status_text == "HAND UP" and horizontal_text == "right side")
            
            PREV_SLIDE = (finger_count ==2 and status_text == "HAND UP" and horizontal_text == "left side")
            
            play_pause = (finger_count ==5 and status_text == "HAND UP" and horizontal_text == "center")
            BRIGHTNESS_UP = thumb_up
            BRIGHTNESS_DOWN = thumb_down
            
            SCROLL_UP = (finger_count ==4 and status_text=="HAND DOWN"  )
            SCROLL_DOWN = (finger_count ==4  and status_text=="HAND UP")


            
            VOLUME_UP = (finger_count <2 and horizontal_text == "right side")        
            VOLUME_DOWN = (finger_count <2 and horizontal_text == "left side")


 
            if NEXT_SLIDE or PREV_SLIDE or play_pause or VOLUME_UP or VOLUME_DOWN or BRIGHTNESS_UP or BRIGHTNESS_DOWN or SCROLL_UP or SCROLL_DOWN:
               current_time = time.time()

               if gesture_start_time == 0: # gesture just started
                  gesture_start_time = current_time

               hold_time = current_time - gesture_start_time
               hold_progress = hold_time / GESTURE_HOLD_TIME   

               if hold_progress >= 1.0:
                     

                    if NEXT_SLIDE:
                       gesture_text = "NEXT SLIDE"
                       pyautogui.press('right')
                    elif PREV_SLIDE:
                       gesture_text = "PREVIOUS SLIDE"
                       pyautogui.press('left')
                    elif play_pause:
                       gesture_text = "PLAY/PAUSE"
                       pyautogui.press('space')
                    elif VOLUME_UP:
                       gesture_text = "VOLUME UP"
                       pyautogui.press('volumeup')
                    elif VOLUME_DOWN: 
                       gesture_text = "VOLUME DOWN"
                       pyautogui.press('volumedown') 
                    elif BRIGHTNESS_UP:
                        gesture_text = "BRIGHT+ ✓"
                        pyautogui.press('brightnessup')

                    elif BRIGHTNESS_DOWN:
                        gesture_text = "BRIGHT- ✓"
                        pyautogui.press('brightnessdown')

                    elif SCROLL_UP:
                        gesture_text = "SCROLL↑ ✓"
                        pyautogui.scroll(120)

                    elif SCROLL_DOWN:
                        gesture_text = "SCROLL↓ ✓"
                        pyautogui.scroll(-120)               
                    gesture_start_time = 0
                    

            else:
                   gesture_start_time = 0







            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

            cv2.putText(
             frame,              # image to draw on
             status_text,        # text
             (30, 50),           # position (x, y) in pixels
             cv2.FONT_HERSHEY_SIMPLEX,  # font
             1,                  # font scale (size)
             color,              # text color (B,G,R)
             2,                  # thickness
             cv2.LINE_AA         # line type
             )
            
            ## finger count
            finger_text = f"FINGERS: {finger_count}"
            cv2.putText(frame, finger_text, (30, 200), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
            # horizontal position text
            cv2.putText(frame,horizontal_text,(30,100),cv2.FONT_HERSHEY_SIMPLEX,1,horizontal_color,2)

            ## command text
            cv2.putText(frame,command,(30,150),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,255),2)

            ## gesture text
            cv2.putText(frame,gesture_text,(30,250),cv2.FONT_HERSHEY_SIMPLEX,1,(0,165,255),2)


# Get middle finger tip coordinates (landmark 8)
            h, w, c = frame.shape
            cx = int(handLms.landmark[12].x * w)
            cy = int(handLms.landmark[12].y * h)
            cv2.circle(frame, (cx, cy), 15, (255, 0, 255), cv2.FILLED)
    cv2.imshow("Image",frame)
    if cv2.waitKey(6) & 0xFF == ord('q'):
        break    

        

    



cap.release()
cv2.destroyAllWindows()



