# Reference: https://docs.opencv.org/4.12.0/dc/da5/tutorial_py_drawing_functions.html
# Refernce: time-measurement https://docs.opencv.org/4.12.0/dc/d71/tutorial_py_optimization.html
import numpy as np
import cv2 as cv
from .read import read_and_display


def add_trying_transformations(frame: np.ndarray) -> np.ndarray:
		start_ticks = cv.getTickCount()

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

		end_ticks = cv.getTickCount()
		print(
				f"Total time taken to operate = {(end_ticks-start_ticks)/cv.getTickFrequency():.4f} seconds.")
		return frame


def draw_watermark_logo(frame, top_left=(10, 10), size=256, echo=False):
		start_ticks = cv.getTickCount()
		l, t = top_left[0], top_left[1]
		r, b = l+size, t+size

		# percentage of size
		def rem(p): return int(p * size)

		# colors
		blue = (170, 94, 46)

		# ellipses on three of the corners for rounded looks
		cv.ellipse(frame, center=(l+rem(0.15), t+rem(0.15)), axes=(rem(0.15), rem(0.15)),
							 angle=0, startAngle=180, endAngle=270, color=blue, thickness=-1)
		cv.ellipse(frame, center=(r-rem(0.15), t+rem(0.15)), axes=(rem(0.15), rem(0.15)),
							 angle=90, startAngle=180, endAngle=270, color=blue, thickness=-1)
		cv.ellipse(frame, center=(l+rem(0.15), b-rem(0.15)), axes=(rem(0.15), rem(0.15)),
							 angle=-90, startAngle=180, endAngle=270, color=blue, thickness=-1)

		# lines of width of that of ellipse gap; line thickness is from the center
		cv.line(frame, pt1=(l+rem(0.15), t+rem(0.075)),
						pt2=(r-rem(0.15), t+rem(0.075)), color=blue, thickness=rem(0.15))
		cv.line(frame, pt1=(l+rem(0.075), t+rem(0.15)),
						pt2=(l+rem(0.075), b-rem(0.15)), color=blue, thickness=rem(0.15))
		cv.line(frame, pt1=(r-rem(0.075), t+rem(0.15)),
						pt2=(r-rem(0.075), b-rem(0.15)), color=blue, thickness=rem(0.15))
		cv.line(frame, pt1=(l+rem(0.15), b-rem(0.075)),
						pt2=(r-rem(0.15), b-rem(0.075)), color=blue, thickness=rem(0.15))

		# rectangle
		cv.rectangle(frame, pt1=(l+rem(0.15), t+rem(0.15)),
								 pt2=(r-rem(0.15), b-rem(0.15)), color=blue, thickness=-1)

		# cat ears at bottom
		cv.fillPoly(frame, pts=[np.array(
				[[r, b], [r, b-rem(0.15)], [r-rem(0.15), b]])], color=(255, 255, 255))

		# white circle
		cv.circle(frame, center=((l+r)//2, (t+b)//2), radius=((r-1)//2) -
							rem(0.05), color=(255, 255, 255), thickness=-1)

		# inner white k; one assumption is fontscale * thickness == height nearly
		font = cv.FONT_HERSHEY_SIMPLEX
		cv.putText(frame, "K", org=(l+rem(0.10)*rem(0.027)//2, b-rem(0.10)*rem(0.027)//2), fontFace=font,
							 fontScale=rem(0.02), color=blue, thickness=rem(0.10), lineType=cv.LINE_AA)

		end_ticks = cv.getTickCount()
		if echo:
				print(
						f"Total time taken to operate = {(end_ticks-start_ticks)/cv.getTickFrequency():.8f} seconds.")

if __name__ == "__main__":
		read_and_display(
				img_path="./assets/images/sample.jpg",
				transformation=draw_watermark_logo,
				window_name="Drawing functions practice"
		)
