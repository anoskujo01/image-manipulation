import cv2
import numpy as np
image=cv2.imread('example.jpg')
if image is None:
    print("Error: image not found")
    exit()
cv2.imshow("original image",image)
(h,w)=image.shape[:2]
center=(w//2,h//2)
matrix=cv2.getRotationMatrix2D(center,45,1.0)
rotated=cv2.warpAffine(image,matrix,(w,h))
cv2.imshow("Rotated image",rotated)
cropped=image[50:300,100:400]
cv2.imshow("cropped image",cropped)
bright=cv2.convertScaleAbs(image,alpha=1,beta=50)
dark=cv2.convertScaleAbs(image,alpha=1, beta=50)
cv2.imshow("bright image",bright)