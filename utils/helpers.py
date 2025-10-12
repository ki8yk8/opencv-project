import cv2 as cv

def resize_proportionally(frame, /, width=500):
	# existing height and width of image
	h, w = frame.shape[:2]

	# new height of image is proportional to width
	nw = width
	nh = (h*nw)//w

	# returning resized frame
	return cv.resize(frame, (nw, nh))
	
def show_image(winname, frame, width=500, wait=True):
	frame = frame.copy()
	# while showing proportionality should be maintained but image should be resized small for proper view
	resized_frame = resize_proportionally(frame, width=width)
	cv.imshow(winname, resized_frame)
	
	# wait until a key is pressed
	if wait:
		cv.waitKey(0)