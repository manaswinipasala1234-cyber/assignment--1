#Resizing an Image

import cv2

img = cv2.imread("imgg.jpg")
print("Original shape:", img.shape)   # (height, width, channels)

# ── RESIZE to fixed dimensions ────────────────────────────────────────────────
img_resize = cv2.resize(img, (256, 256))
print("Resized shape:", img_resize.shape)
cv2.imshow("256x256",   img_resize)
cv2.waitKey(0)
cv2.destroyAllWindows()


# # ── RESIZE to fixed dimensions ────────────────────────────────────────────────
height, width = img.shape[:2]
img_resize = cv2.resize(img, (width * 2, height // 2))  
cv2.imshow("Resized",   img_resize)
cv2.waitKey(0)
cv2.destroyAllWindows() 

# ── RESIZE by scale factor ────────────────────────────────────────────────────
img_half   = cv2.resize(img, None, fx=0.5, fy=0.5)   # 50 % of original
cv2.imshow("Half size", img_half)
cv2.waitKey(0)
cv2.destroyAllWindows()


img_double = cv2.resize(img, None, fx=2.0, fy=2.0)   # 200 % of original
cv2.imshow("Double size", img_double)
cv2.waitKey(0)
cv2.destroyAllWindows()

img_resized_area = cv2.resize(img, (256, 256), interpolation=cv2.INTER_AREA)
cv2.imshow("Resized size", img_resized_area)
cv2.waitKey(0)
cv2.destroyAllWindows()



 