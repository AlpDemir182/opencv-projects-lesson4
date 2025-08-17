import cv2
import numpy as np

image1 = cv2.imread("dog3.png")
image2 = cv2.imread("dog4.png")
image3 = cv2.imread("superhero1.png")
image4 = cv2.imread("scenery1.png")
image5 = cv2.imread("pikachu.png")

cv2.imshow("original image", image1)
cv2.waitKey(0)

cv2.imshow("original image", image2)
cv2.waitKey(0)

borderimage = cv2.copyMakeBorder(image1, 40, 40, 40, 40, cv2.BORDER_CONSTANT, value= 1)
cv2.imshow("bordered image", borderimage)
cv2.waitKey(0)

borderimage2 = cv2.copyMakeBorder(image3, 30, 30, 30, 30, cv2.BORDER_CONSTANT, value= 1)
cv2.imshow("bordered image", borderimage2)
cv2.waitKey(0)

reflected_borders = cv2.copyMakeBorder(image3, 40, 40, 40, 40, cv2.BORDER_REFLECT, value= 1)
cv2.imshow("reflected image", reflected_borders)
cv2.waitKey(0)

cv2.destroyAllWindows()
