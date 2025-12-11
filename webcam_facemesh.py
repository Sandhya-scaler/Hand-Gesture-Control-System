import cv2
import mediapipe as mp

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh()
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(1)

while True:
    ret,frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame,1)
    rgb_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

    results = face_mesh.process(rgb_frame)

    if results.multi_face_landmarks:
        for faceLms in results.multi_face_landmarks:
            for id,lm in enumerate(faceLms.landmark):
                # print(id,lm.x,lm.y,lm.z) ## print all landmark positions
                ## draw landmark on face
                h,w,c = frame.shape
                cx,cy = int(lm.x*w), int(lm.y*h)
                cv2.putText(frame,str(id),(cx,cy),cv2.FONT_HERSHEY_PLAIN,0.7,(0,255,0),1)
                # cv2.circle(frame,(cx,cy),3,(255,0,255),-1)
                mp_draw.draw_landmarks(frame,faceLms,mp_face_mesh.FACE_CONNECTIONS)

        cv2.imshow("Webcam FaceMesh",frame)        

    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break    

cap.release()                        