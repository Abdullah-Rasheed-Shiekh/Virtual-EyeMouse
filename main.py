import cv2
import numpy as np
import mediapipe as mp
import pyautogui as pag
camera = cv2.VideoCapture(0)
face_mesh = mp.solutions.face_mesh.FaceMesh(refine_landmarks=True)
screen_width, screen_height = pag.size()
while True:
    _, frame = camera.read()
    frame = cv2.flip(frame, 1)  # Flip the frame horizontally
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    output = face_mesh.process(rgb_frame)
    landmarks = output.multi_face_landmarks
    frame_height, frame_width, _ = frame.shape
    if landmarks:
        landmarksPoints = landmarks[0].landmark
        for id, landmark in enumerate(landmarksPoints[474:478]):
            x=int(landmark.x* frame_width)
            y=int(landmark.y* frame_height)
            cv2.circle(frame, (x, y), 6, (0, 255, 0), -1)
            if id==1:
                screen_X = screen_width/frame_width * x
                screen_Y = screen_height/frame_height * y
                pag.moveTo(screen_X, screen_Y)
        left = [landmarksPoints[145], landmarksPoints[159]]
        for landmark in left:
            x=int(landmark.x* frame_width)
            y=int(landmark.y* frame_height)
            cv2.circle(frame, (x, y), 4, (0, 255, 255), -1)
        if(left[0].y-left[1].y)<0.02:
            print("Left Click")
            pag.click()                
        cv2.imshow("Camera Feed", frame)
        cv2.waitKey(1)
