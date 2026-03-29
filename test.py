import cv2
import matplotlib.pyplot as plt
import random
import numpy as np
img_test = cv2.imread('image1.png', cv2.IMREAD_COLOR)

# for i in range(random.randint(0, 250)):
#     for j in range(random.randint(0, 250)):
#         img_test[i][j] = [random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)]

# part = img_test[600:900, 700:1000]

# img_test[0:300, 0:300] = part

# cv2.imshow('image', img_test)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

capture = cv2.VideoCapture(0)

while True:
    ret, frame = capture.read()

    width = int(capture.get(3))
    height = int(capture.get(4))

    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    upper_red = np.array([10, 255, 255])
    lower_red = np.array([0, 100, 100])

    mask = cv2.inRange(hsv, lower_red, upper_red)
    result = cv2.bitwise_and(frame, frame, mask=mask)

    cv2.imshow('Webcam', result)
    cv2.imshow('Mask', mask)

    if cv2.waitKey(1) == ord('q'):
        break

capture.release()
cv2.destroyAllWindows()