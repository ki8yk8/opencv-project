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


if __name__ == "__main__":
    read_and_display(
        img_path="./assets/images/sample.jpg",
        transformation=add_trying_transformations,
        window_name="Drawing functions practice"
    )
