# Contains functions for flattening the image by applying image transformations
from .helpers import show_image

import numpy as np
import math


def sort_corner_points(points, clockwise=True):
    # it is just like sitting in center and rotating your head to find the next point.
    # center is centroid, and rotating head is defined by angle
    cx, cy = points.mean(axis=0)

		# choose atan2 because it considers, sign for quadrants, and also doesn't causes divide by zero error
    clockwise_points = sorted(
        points, key=lambda p: math.atan2(p[1]-cy, p[0]-cx))

    if not clockwise:
        clockwise_points.reverse()

    return clockwise_points


def flatten_image(frame, corners, /, visualize=False):
    # 1. sorting the corners in clockwise fashion
    # TODO: Research and find how it is done
    if visualize:
        show_image("Presepective Change", frame)

    return frame


if __name__ == "__main__":
    pts = np.array([[20, 30], [150, 140], [130, 25], [15, 145]])
    print(sort_corner_points(pts))
