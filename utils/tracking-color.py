# References: https://docs.opencv.org/4.12.0/df/d9d/tutorial_py_colorspaces.html
import cv2 as cv
import numpy as np

# a range of +- 10 is recommended for min and max
def get_color_mask(frame, min_hsv, max_hsv):
	mask = cv.inRange(frame, lowerb=min_hsv, upperb=max_hsv)

	return mask

if __name__ == "__main__":
	# analysis shows papers are white, so low saturation high value
	# for black objects, brightness is low value
	# for blue object, let us use hue 130
	frame = cv.imread("./assets/images/sample.jpg")

	# resizing is needed; everything to 400 x proportional amount
	w, h = frame.shape[:2]
	nw, nh = 500, (h*500)//w
	frame = cv.resize(frame, (nw, nh))

	hsv_frame = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

	# defining range; [min, max]
	blue_range = np.array([[100, 150, 50], [130, 255, 255]])
	black_range = np.array([[0, 0, 0], [255, 255, 40]])
	white_range = np.array([[0, 0, 180], [179, 80, 255]])

	blue_mask = get_color_mask(hsv_frame, blue_range[0], blue_range[1])
	black_mask = get_color_mask(hsv_frame, black_range[0], black_range[1])
	white_mask = get_color_mask(hsv_frame, white_range[0], white_range[1])

	cv.imshow("Original image", frame)
	cv.imshow("Blue mask", blue_mask)
	cv.imshow("Black mask", black_mask)
	cv.imshow("White mask", white_mask)

	# showing only paper region
	res = cv.bitwise_and(frame, frame, mask=white_mask)
	cv.imshow("White colors only", res)

	cv.waitKey(0)
	cv.destroyAllWindows()