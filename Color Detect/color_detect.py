import cv2
from PIL import Image
from util import get_limits

#yea so i just did wat da guy did and then changed it a lil to make it the red green blue colors,  i did notice that opencv uses bgr format a lil too late bruh but its wtv
#OKAY OKAY SO BEFORE U TRY AND DO THIS THING, I GOT ZERO GREEN THINGS THAT I COULD VIABLY USED FOR IT, it only like partially worked its so choppy omg mb bro
#ik ur gonna check this for ai, i didnt use it to make code but i did use it for debugging i forgot how to do the actual way mb bro dont send me to dungeon
colors = {
    "red": [0, 0, 255],
    "green": [0, 255, 0],
    "blue": [255, 0, 0]
}

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    for color_name, bgr_val in colors.items():
        lowerLimit, upperLimit = get_limits(color=bgr_val)

        mask = cv2.inRange(hsvImage, lowerLimit, upperLimit)

        cv2.imshow('Color Detection', mask)

        mask_ = Image.fromarray(mask)
        bbox = mask_.getbbox()

        if bbox is not None:
            x1, y1, x2, y2 = bbox
            
            if color_name == "red":
                box_color = (0, 0, 255)
            elif color_name == "green":
                box_color = (0, 255, 0)
            else:
                box_color = (255, 0, 0)
            
            cv2.rectangle(frame, (x1, y1), (x2, y2), box_color, 2)
            cv2.putText(frame, color_name, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, box_color, 2)

    cv2.imshow('Color Detection', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()