import cv2
import matplotlib.pyplot as plt

# Read image
img = cv2.imread("download.jpeg")

# Convert BGR → RGB for matplotlib
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

plt.imshow(img_rgb)
plt.axis('off')
plt.title("Original Image with Coordinates")
plt.show()

#Step 2: Crop (y1:y2, x1:x2)
# Make sure y1 < y2 and x1 < x2 when slicing.
y1, y2, x1, x2 = 30, 138, 67, 200
cropped = img[y1:y2, x1:x2]

#Step 3: Show cropped image
cv2.imshow("Cropped Image", cropped)
cv2.waitKey(0)
cv2.destroyAllWindows()