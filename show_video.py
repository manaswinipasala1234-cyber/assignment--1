import cv2

cap = cv2.VideoCapture("waterfall.webm")

while True:
    ret, frame = cap.read()   # read frame-by-frame
    
    if not ret:
        break   # stop when video ends

    cv2.imshow("Video", frame)

    if cv2.waitKey(100) & 0xFF == ord('q'):
        break   # press 'q' to exit