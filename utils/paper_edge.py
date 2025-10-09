# This contains function related to paper edge detection i.e. corner detection
import numpy as np
import cv2 as cv

from .helpers import show_image


def get_corner_points(frame, /, visualize=False):
    # for now assume following points which are true for the sample images.
    # features to detect the actual points will be implemented later
    corners = np.array([[707, 302], [24, 3022], [2629, 3509], [2938, 595]])

    if visualize:
        visualize_corner_points(frame, corners)

    return corners


def visualize_corner_points(frame, corner_points):
    frame = frame.copy()
    
    cv.polylines(frame, pts=np.array(
        [corner_points]), isClosed=True, color=(6, 245, 145), thickness=10)

		# add circles on the top that are big for better visualizations
    for pt in corner_points:
        cv.circle(frame, center=pt, radius=50, color=(6, 245, 145), thickness=-1)

    show_image("Corner points visualized", frame)
