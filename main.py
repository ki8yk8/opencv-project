import cv2 as cv
import numpy as np

from utils.paper_edge import get_corner_points
from utils.prespective import flatten_image
from utils.effects import denoise_image
from utils.helpers import show_image


def main(image_path, /, save_path, visualize=False):
		image_frame = cv.imread(image_path)
		show_image("Input image", image_frame)

		# denoise the given image
		denoised_frame = denoise_image(image_frame, visualize=visualize)

		# get the corner points for the given image
		corner_points = get_corner_points(denoised_frame, visualize=visualize)
		flattened_frame = flatten_image(
				denoised_frame, corner_points, visualize=visualize)

		if visualize:
				cv.destroyAllWindows()

		save_status = cv.imwrite(save_path, flattened_frame)
		if not save_status:
				raise Exception("Could not save image")


if __name__ == "__main__":
		main("./assets/images/sample.jpg",
				 save_path="./assets/output.png", visualize=True)
