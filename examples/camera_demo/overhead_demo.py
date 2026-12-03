import sys
sys.path.append('../../src')
from OverheadCamera import gather_camera_image
import cv2 as cv2


img = gather_camera_image("10.1.1.57")

print(img)

success = cv2.imwrite("output_image.png", img)