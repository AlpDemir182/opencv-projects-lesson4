import cv2
import numpy as np

image1 = cv2.imread("dog3.png")

cv2.imshow("original image", image1)
cv2.waitKey(0)

greyimage = cv2.cvtColor(image1, cv2.COLOR_BGR2GRAY)
cv2.imshow("greyscale image", greyimage)
cv2.waitKey(0)

cv2.destroyAllWindows()