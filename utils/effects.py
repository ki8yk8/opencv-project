# contains functions for applying image effects including bw, edges only, and denoising the image
import cv2 as cv
from .helpers import show_image


def denoise_image(frame, /, visualize=False):
		frame = frame.copy()
		denoised_frame = cv.fastNlMeansDenoisingColored(
				frame, dst=None, h=10, hColor=10, templateWindowSize=7, searchWindowSize=21)

		# TODO: should implement this to remove the noise present in the image
		if visualize:
				show_image("Denoised Image", denoised_frame)

		return denoised_frame


def grayscale(frame):
		frame = cv.cvtColor(frame, code=cv.COLOR_BGR2GRAY)

		# just to ensure the image have 3 channels
		frame = cv.cvtColor(frame, code=cv.COLOR_GRAY2BGR)

		return frame


def simple_thresholding(type, invert=False):
		map = {
				"binary": cv.THRESH_BINARY_INV if invert else cv.THRESH_BINARY,
				"trunc": cv.THRESH_TRUNC,
				"tozero": cv.THRESH_TOZERO_INV if invert else cv.THRESH_TOZERO,
		}

		def func(frame, visualize=False):
				_, dst = cv.threshold(frame, thresh=127, maxval=255,
																	 type=map[type])
				
				if visualize:
					show_image(f"Simple Thresholding - {map[type]}", dst)

				return dst

		return func
