# This contains function related to paper edge detection i.e. corner detection
import numpy as np
import cv2 as cv

from .helpers import show_image

registred_corner_pts = []


def register_or_remove_point(event, x, y, flags, param):
    global registred_corner_pts
    threshold = 50

    if event == cv.EVENT_LBUTTONDOWN:
        # find if the point already exists with certain threshold
        for i, (p_x, p_y) in enumerate(registred_corner_pts):
            if p_x-threshold <= x and x <= p_x+threshold and p_y-threshold <= y and y <= p_y+threshold:
                registred_corner_pts.pop(i)
                return

        registred_corner_pts.append((x, y))


def rescale_points(points, current, target):
    c_w, c_h = current
    t_w, t_h = target

    scale_x, scale_y = t_w/c_w, t_h/c_h

    return (np.array(points, dtype=np.float32) * [scale_x, scale_y]).astype(np.int32)


def get_corner_points(frame, /, visualize=False):
    # resetting the registered_corner_points
    global registred_corner_pts
    registred_corner_pts = []

    height, width = frame.shape[:2]
    target_w = 600
    target_h = int((height*target_w)/width)

    # register callback
    cv.namedWindow("Select 4 corner points")
    cv.setMouseCallback("Select 4 corner points", register_or_remove_point)

    while True:
        visualize_corner_points(frame, rescale_points(registred_corner_pts, (target_w, target_h), (width, height)) if len(
            registred_corner_pts) >= 1 else registred_corner_pts, name="Select 4 corner points", wait=False, width=target_w)

        cv.waitKey(1)

        if len(registred_corner_pts) == 4:
            break
    cv.destroyWindow("Select 4 corner points")

    registred_corner_pts = rescale_points(
        registred_corner_pts, (target_w, target_h), (width, height))
    if visualize:
        visualize_corner_points(frame, registred_corner_pts)

    return registred_corner_pts


def visualize_corner_points(frame, corner_points, width=500, name="Corner points visualized", wait=True):
    frame = frame.copy()

    cv.polylines(frame, pts=np.array(
        [corner_points]), isClosed=True, color=(6, 245, 145), thickness=10)

    # add circles on the top that are big for better visualizations
    for pt in corner_points:
        cv.circle(frame, center=pt, radius=50,
                  color=(6, 245, 145), thickness=-1)

    show_image(name, frame, width=width, wait=wait)
