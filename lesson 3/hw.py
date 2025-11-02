import cv2

img = cv2.imread('person.png')
cv2.imshow('original', img)
cv2.waitKey(0)
cv2.destroyAllWindows()

gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow('gray', gray_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

edges = cv2.Canny(img, 100, 200)
cv2.imshow('edges', edges)
cv2.waitKey(0)
cv2.destroyAllWindows()

hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
cv2.imshow('hsv', hsv_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
