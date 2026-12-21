import cv2

imread = cv2.imread('CR_7.jpg')

#sobel
sobel_x = cv2.Sobel(
    imread,
    cv2.CV_64F,
    1,
    0,
    ksize=17
)
sobel_y = cv2.Sobel(
    imread,
    cv2.CV_64F,
    0,
    1,
    ksize=17
)
#Median
median_blur = cv2.medianBlur(
    imread,
    29
)
#Gaussian
Gaussian_blur = cv2.GaussianBlur(
    imread,
    (29, 29),
    0
)
#laplacian
laplacian_edges = cv2.Laplacian(
    imread,
    cv2.CV_64F,
    ksize=7
)
#Canny
canny_edges = cv2.Canny(
    imread,
    175,
    200
)

cv2.imshow('My Image', {the_image}) #whatever method u want to use, just replace {the_image} with the variable name of the image you want to display
cv2.waitKey(0)