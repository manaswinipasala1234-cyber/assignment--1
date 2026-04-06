import cv2
import matplotlib.pyplot as plt

# Read image
img = cv2.imread("imgg.jpg")
if img is None:
    raise FileNotFoundError("imgg.jpg not found in the current folder")

# Crop coordinates: y1:y2, x1:x2
y1, y2, x1, x2 = 30, 138, 67, 200
cropped = img[y1:y2, x1:x2]

# Resize image to a fixed size
resized = cv2.resize(img, (256, 256))

# Rotate image 90 degrees clockwise
rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

# Convert BGR to RGB for matplotlib display
images = [img, cropped, resized, rotated]
images_rgb = [cv2.cvtColor(image, cv2.COLOR_BGR2RGB) for image in images]
titles = ["Original", "Cropped", "Resized", "Rotated"]

fig, axes = plt.subplots(1, 4, figsize=(18, 6))
for ax, image, title in zip(axes, images_rgb, titles):
    ax.imshow(image)
    ax.set_title(title)
    ax.axis("off")
cv2.imwrite("original.png",img)
cv2.imwrite("cropped.png",cropped)
cv2.imwrite("resized.png",resized)
cv2.imwrite("rotated.png",rotated)
plt.tight_layout()
plt.show()

# Optional: also show each transformed image in separate OpenCV windows
cv2.imshow("Original", img)
cv2.imshow("Cropped", cropped)
cv2.imshow("Resized", resized)
cv2.imshow("Rotated", rotated)
cv2.waitKey(0)
cv2.destroyAllWindows()