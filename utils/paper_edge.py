# This contains function related to paper edge detection i.e. corner detection
import numpy as np
import cv2 as cv

from .helpers import show_image


def get_corner_points(frame, /, visualize=False):
		# copying the frame to avoid copy by reference
		frame = frame.copy()
		img_area = frame.shape[0] * frame.shape[1]

		# 1. image to grayscale and blur
		grayscale = cv.cvtColor(frame, code=cv.COLOR_BGR2GRAY)
		blurred = cv.GaussianBlur(grayscale, (5, 5), 0)

		# 2. applying canny edge detection
		edges = cv.Canny(blurred, threshold1=50, threshold2=150)

		# 3. finding contours 
		contours, _ = cv.findContours(edges, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)

		# 4. sorting the contours by area. Since, largest thing on the image will be a paper
		contours = sorted(contours, key=cv.contourArea, reverse=True)

		paper_contour = None
		maxArea = 0
		for contour in contours:
			peri = cv.arcLength(contour, True)
			approx = cv.approxPolyDP(contour, 0.02*peri, True)
			if len(approx) == 4:
				area = cv.contourArea(approx)
				if area > maxArea:
					paper_contour = approx
					maxArea = area
		
		if paper_contour is None:
			raise Exception("Could not find paper contour")

		pts = paper_contour.reshape(4, 2)
		
		# for now assume following points which are true for the sample images.
		# features to detect the actual points will be implemented later
		if visualize:
				visualize_corner_points(frame, pts)

		return pts


def visualize_corner_points(frame, corner_points):
		frame = frame.copy()
		
		cv.polylines(frame, pts=np.array(
				[corner_points]), isClosed=True, color=(6, 245, 145), thickness=10)

		# add circles on the top that are big for better visualizations
		for pt in corner_points:
				cv.circle(frame, center=pt, radius=50, color=(6, 245, 145), thickness=-1)

		show_image("Corner points visualized", frame)
