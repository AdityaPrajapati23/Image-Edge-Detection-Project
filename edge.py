import cv2
import numpy as np

def detect_edges(image_path):
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (3,3), 0)

    # Sobel
    sobelx = cv2.Sobel(blur, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(blur, cv2.CV_64F, 0, 1, ksize=3)
    sobel = np.sqrt(sobelx**2 + sobely**2)

    # Prewitt
    kernelx = np.array([[1,0,-1],[1,0,-1],[1,0,-1]])
    kernely = np.array([[1,1,1],[0,0,0],[-1,-1,-1]])
    prewittx = cv2.filter2D(blur, -1, kernelx)
    prewitty = cv2.filter2D(blur, -1, kernely)
    prewitt = prewittx + prewitty

    # Laplacian
    laplacian = cv2.Laplacian(blur, cv2.CV_64F)

    # Canny
    canny = cv2.Canny(blur, 100, 200)

    # Save outputs
    cv2.imwrite("static/output/sobel.jpg", np.uint8(np.absolute(sobel)))
    cv2.imwrite("static/output/prewitt.jpg", np.uint8(np.absolute(prewitt)))
    cv2.imwrite("static/output/laplacian.jpg", np.uint8(np.absolute(laplacian)))
    cv2.imwrite("static/output/canny.jpg", canny)

    return True