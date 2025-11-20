import cv2 

#Image Croping 

#img = cv2.imread('PHOTOS\Cat.jpg')
#crop = img[100:300, 100:350]

#cv2.imshow("Original", img)
#cv2.imshow("Crop", crop)

#cv2.waitKey(0)
#cv2.destroyAllWindows()

#----------------------------------------------------------------------
#Image Rotation 

#img = cv2.imread('PHOTOS\Cat.jpg')
#ROTATION FOR 90 DEGREE
#rotate90 = cv2.rotate(img,cv2.ROTATE_90_CLOCKWISE)
#ROTATION FOR 180 DEGREE
#rotate180 = cv2.rotate(img, cv2.ROTATE_180)                

#cv2.imshow("Img", img)
#cv2.imshow("Rotate", rotate180)

#cv2.waitKey(0)
#cv2.destroyAllWindows()

#-----------------------------------------------------------------------

#General Rotation Different Angle

#img = cv2.imread('PHOTOS\Cat.jpg')

#(h,w) = img.shape[:2]
#center = (w//2,h//2)

#M = cv2.getRotationMatrix2D(center, 180, 3.0)
#rotated = cv2.warpAffine(img, M,(w,h))

#cv2.imshow("Rotation", rotated)
#cv2.waitKey(0)
#cv2.destroyAllWindows()

#-----------------------------------------------------------------------

#CHALLENGES ACTIVITY

#Challenge 1:
#Resize the image to:
#150×150
#50% smaller
#3× bigger

img = cv2.imread("PHOTOS\Cat.jpg")
#Resize image to 150x150
#resize = cv2.resize(img,(150,150))

#Resize Image to 50% smaller
#resize = cv2.resize(img,None, fx=0.5,fy=0.5)

#Resize Image to 3x Bigger 
resize = cv2.resize(img, None, fx=3, fy=3)
cv2.imshow("Resize", resize)

cv2.waitKey(0)
cv2.destroyAllWindows()