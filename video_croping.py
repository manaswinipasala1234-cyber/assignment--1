import cv2

cap = cv2.VideoCapture("waterfall.webm")

# Crop region
x1, y1 = 100, 120
x2, y2 = 400, 200

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Crop the frame
    cropped = frame[y1:y2, x1:x2]

    # Show cropped frame
    cv2.imshow("Cropped Video", cropped)
    cv2.imwrite("Cropped Video",cropped)

    # Press 'q' to quit
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()