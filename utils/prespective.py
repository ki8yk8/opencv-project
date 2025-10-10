# Contains functions for flattening the image by applying image transformations
from .helpers import show_image

import cv2 as cv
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

		return np.array(clockwise_points, dtype=np.float32)


def flatten_image(frame, corners, /, visualize=False):
		# copying the frame to remove reference
		frame = frame.copy()

		# 1. sorting the corners in clockwise fashion
		corners = sort_corner_points(corners)
		
		# 2. computing the width and height of paper across different sides
		w_t = np.linalg.norm(corners[0]-corners[1])
		h_r = np.linalg.norm(corners[1]-corners[2])
		w_b = np.linalg.norm(corners[2]-corners[3])
		h_l = np.linalg.norm(corners[3]-corners[0])

		# 3. maximum heights and widths will be final paper dimension
		w, h = int(max(w_t, w_b)), int(max(h_l, h_r))

		# 4. creating initial coordinates and final coordinates as a result of transformation
		# Be cautious about dtypes in opencv
		initial_pts = corners
		final_pts = np.array([
			[0, 0],
			[w, 0],
			[w, h],
			[0, h]
		], dtype=np.float32)

		# 5. finding the matrix that does this prespective transformation
		# Remember affine = flat world, and prespective = real camera effect
		M = cv.getPerspectiveTransform(initial_pts, final_pts)

		# 6. transform based on the above matrix
		frame_T = cv.warpPerspective(src=frame, M=M, dsize=(w, h))

		# TODO: Research and find how it is done
		if visualize:
				show_image("Presepective Change", frame_T)

		return frame_T


if __name__ == "__main__":
		pts = np.array([[20, 30], [150, 140], [130, 25], [15, 145]])
		print(sort_corner_points(pts))
