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
