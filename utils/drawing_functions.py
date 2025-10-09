# Reference: https://docs.opencv.org/4.12.0/dc/da5/tutorial_py_drawing_functions.html
import numpy as np
import cv2 as cv
from read import read_and_display


def add_trying_transformations(frame: np.ndarray) -> np.ndarray:
    # drawing a line
    cv.line(frame, pt1=(0, 0), pt2=(
        100, 100), color=(20, 255, 50), thickness=5)

    # drawing a rectangle; you need top left and bottom right corners
    cv.rectangle(frame, pt1=(10, 10), pt2=(110, 110),
                 color=(255, 0, 0), thickness=5)

    # drawing circle
    cv.circle(frame, center=(50, 50), radius=10,
              color=(255, 255, 255), thickness=-1)

    # drawing ellipse: axes = (major axis length, minor axis length)
    # angle = rotation angle, startAngle, endAngle = cropping angles
    cv.ellipse(frame, center=(100, 100), axes=(50, 40), angle=0,
               startAngle=0, endAngle=45, color=(0, 255, 0), thickness=-1)

    # forms a trianlge
    cv.polylines(frame, pts=[np.array([[0, 0], [10, 0], [10, 10]])],
                 isClosed=True, color=(255, 0, 0), thickness=5)

    # adding text
    font = cv.FONT_HERSHEY_SIMPLEX
    cv.putText(frame, "Trying", org=(10, 500), fontFace=font,
               fontScale=10, color=(255, 255, 255), thickness=2)
    return frame


def draw_watermark_logo(frame, top_left=(10, 10), size=256):
    l, t = top_left[0], top_left[1]
    r, b = l+size, t+size
			
		# percentage of size
    rem = lambda p: int(p * size)
    
		# rectangle
    cv.rectangle(frame, pt1=(l, t), pt2=(r, b), color=(255, 0, 0), thickness=-1)
    # cat ears at bottom
    cv.fillPoly(frame, pts=[np.array([[r, b], [r, b-rem(0.15)], [r-rem(0.15), b]])], color=(255, 255, 255))
    
		# white circle
    cv.circle(frame, center=((l+r)//2, (t+b)//2), radius=((r-1)//2)-rem(0.05), color=(255, 255, 255), thickness=-1)
    
    # inner white k; one assumption is fontscale * thickness == height nearly
    font = cv.FONT_HERSHEY_SIMPLEX
    cv.putText(frame, "K", org=(l+22*6//2, b-22*6//2), fontFace=font,
               fontScale=6, color=(255, 0, 0), thickness=22, lineType=cv.LINE_AA)

    return frame


if __name__ == "__main__":
    read_and_display(
        img_path="./assets/images/sample.jpg",
        transformation=draw_watermark_logo,
        window_name="Drawing functions practice"
    )
