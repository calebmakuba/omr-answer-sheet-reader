import cv2
import numpy as np
import matplotlib

print("Python libraries loaded")
print("OpenCV version:", cv2.__version__)
print("NumPy version:", np.__version__)
print("Matplotlib version:", matplotlib.__version__)

img = cv2.imread("test.jpg")
if img is None:
    print("Could not read test.jpg - check the file name and folder")
else:
    print("Image loaded, shape (height, width, channels):", img.shape)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Original", img)
    cv2.imshow("Grayscale", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()