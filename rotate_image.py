import cv2
import math

img = cv2.imread("imgg.jpg")
h, w = img.shape[:2]


# # ── Method 1: 45° rotation ─────────────────────

center = (w // 2, h // 2)
M = cv2.getRotationMatrix2D(center, -45, 1.0)
rot_45 = cv2.warpAffine(img, M, (w, h))
# # #
center = (0,0)
M = cv2.getRotationMatrix2D(center, 45, 1.0)
rot_45 = cv2.warpAffine(img, M, (w, h))

cv2.imshow("Original", img)
cv2.imshow("45 degrees (cropped)", rot_45)
cv2.waitKey(0)
cv2.destroyAllWindows()

# ── Method 2: 90 degree rotations ─────────────────────────
rot_90cw  = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
rot_90ccw = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)
rot_180   = cv2.rotate(img, cv2.ROTATE_180)



# ── Display only ─────────────────────────────────────────
cv2.imshow("90 CW", rot_90cw)
cv2.imshow("90 CCW", rot_90ccw)
cv2.imshow("180", rot_180)
cv2.waitKey(0)
cv2.destroyAllWindows()

