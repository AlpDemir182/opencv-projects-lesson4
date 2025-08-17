import cv2
import numpy as np

image1 = cv2.imread("dog4.png")

cv2.imshow("original image", image1)
cv2.waitKey(0)

(rows, columms) = image1.shape[:2]
metrics = cv2.getRotationMatrix2D((columms/2, rows/2), 45, 1)
result = cv2.warpAffine(image1, metrics, (columms, rows))
cv2.imshow("rotated image", result)
cv2.waitKey(0)

cv2.destroyAllWindows()