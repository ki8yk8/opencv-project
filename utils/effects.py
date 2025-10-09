# contains functions for applying image effects including bw, edges only, and denoising the image
from .helpers import show_image


def denoise_image(frame, /, visualize=False):
		# TODO: should implement this to remove the noise present in the image
		if visualize:
				show_image("Denoised Image", frame)

		return frame
