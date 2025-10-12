import cv2 as cv
import numpy as np

from utils.paper_edge import get_corner_points
from utils.prespective import flatten_image
from utils.effects import denoise_image, grayscale, simple_thresholding
from utils.helpers import show_image

EFFECTS = {
		"grayscale": grayscale,
		"binary": simple_thresholding(type="binary", invert=False),
		"binary inverse": simple_thresholding(type="binary", invert=True),
		"trunc": simple_thresholding(type="trunc"),
		"tozero": simple_thresholding(type="tozero"),
		"tozero inverse": simple_thresholding(type="tozero", invert=True),
}


def main(image_path, /, save_path, visualize=False):
		image_frame = cv.imread(image_path)
		show_image("Input image", image_frame)

		# denoise the given image
		# denoised_frame = denoise_image(image_frame, visualize=visualize)
		denoised_frame = image_frame

		# get the corner points for the given image
		# for now let, user click and select the 4 points, also the user when clicked the point again it should disappear
		corner_points = get_corner_points(denoised_frame, visualize=visualize)
		flattened_frame = flatten_image(
				denoised_frame, corner_points, visualize=visualize)

		flattened_frame = EFFECTS["binary"](flattened_frame, visualize=True)

		if visualize:
				cv.destroyAllWindows()

		save_status = cv.imwrite(save_path, flattened_frame)
		if not save_status:
				raise Exception("Could not save image")


if __name__ == "__main__":
		# user enters the path of the folder and all the images inside it are fetched
		# then, each images output is stored in a temp file
		# add the input for the effects here; and the user should be able to choose one of the option; try it or loop it through CLI
		# update the temp
		# apply the watermark if --watermark
		# arrange everything in one PDF and export as a single PDF with given name
		main("./assets/images/sample.jpg",
				 save_path="./assets/output.png", visualize=True)
