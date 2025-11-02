import cv2

pika = cv2.imread('pika.png')
cv2.imshow('pika', pika)
cv2.waitKey(0)
cv2.destroyAllWindows()

#grayscale
# gray_img = cv2.cvtColor(pika,cv2.COLOR_BGR2GRAY)
# cv2.imshow('gray',gray_img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# Using averaging of pixels method to grayscale the image
# Without using the library to grayscale the image

# (row,column)=pika.shape[0:2]
# for i in range(row):
#     for j in range(column):
#         pika[i,j]=sum(pika[i,j])*0.33
# cv2.imshow('grayscale image',pika)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#rotating an image
# (row,column)= pika.shape[:2]
# # getRotationMatrix2D creates a matrix needed for transformation.
# # We want matrix for rotation w.r.t center to 45 degree without scaling.
# M = cv2.getRotationMatrix2D((column/2,row/2),90,1)
# res = cv2.warpAffine(pika,M,(column,row))
# cv2.imwrite('result.jpg',res)

#edge detection
# We are using the Canny Edge Detection Algorithm here
# No need to dive deep into explanation over here
# edges=cv2.Canny(pika,100,200)
# cv2.imwrite('edges.jpg',edges)

#convert the image from one color frame to another
#convert an image from RGB to HSV
hsv_img = cv2.cvtColor(pika,cv2.COLOR_BGR2HSV)
cv2.imshow('result',hsv_img)
cv2.waitKey(0)
cv2.destroyAllWindows()