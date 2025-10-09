# Contains functions for flattening the image by applying image transformations
from .helpers import show_image


def flatten_image(frame, corners, /, visualize=False):
		# TODO: Research and find how it is done
		if visualize:
				show_image("Presepective Change", frame)

		return frame
