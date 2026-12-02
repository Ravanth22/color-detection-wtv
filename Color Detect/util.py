import cv2
import numpy as np

def get_limits(color):
    c = np.uint8([[color]])
    hsvC = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
    hue = hsvC[0][0][0]

    # THIS GUY FREAKING MADE THE HUE SO SMALL FOR GREEN AND IT WAS NOT WORKING FOR SHIITE SO I HAD TO DO ALL THIS BRU OMG
    if color == [0, 255, 0]:
        lowerLimit = np.array([35, 100, 100], dtype=np.uint8)
        upperLimit = np.array([85, 255, 255], dtype=np.uint8)
        return lowerLimit, upperLimit

    
    if hue >= 165:
        lowerLimit = np.array([hue - 10, 100, 100], dtype=np.uint8)
        upperLimit = np.array([180, 255, 255], dtype=np.uint8)
    elif hue <= 15:
        lowerLimit = np.array([0, 100, 100], dtype=np.uint8)
        upperLimit = np.array([hue + 10, 255, 255], dtype=np.uint8)
    else:
        lowerLimit = np.array([hue - 10, 100, 100], dtype=np.uint8)
        upperLimit = np.array([hue + 10, 255, 255], dtype=np.uint8)

    return lowerLimit, upperLimit