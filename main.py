import cv2 as cv
import fitz
import argparse
import os

from utils.paper_edge import get_corner_points
from utils.prespective import flatten_image
from utils.effects import denoise_image, grayscale, simple_thresholding
from utils.helpers import show_image
from utils.drawing_functions import draw_watermark_logo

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
		if visualize:
				show_image("Input image", image_frame)

		# denoise the given image
		# denoised_frame = denoise_image(image_frame, visualize=visualize)
		denoised_frame = image_frame

		# get the corner points for the given image
		# for now let, user click and select the 4 points, also the user when clicked the point again it should disappear
		corner_points = get_corner_points(denoised_frame, visualize=visualize)
		flattened_frame = flatten_image(
				denoised_frame, corner_points, visualize=visualize)

		if visualize:
				cv.destroyAllWindows()

		save_status = cv.imwrite(save_path, flattened_frame)
		if not save_status:
				raise Exception("Could not save image")


if __name__ == "__main__":
		parser = argparse.ArgumentParser(
				description="Converts images to PDFs by cropping easily")

		parser.add_argument(
				"-i", "--input", help="Input folder path. All the images inside this folder is used for making PDF", required=True)
		parser.add_argument(
				"-o", "--output", help="Name of output PDF file", required=True)
		parser.add_argument("--no-watermark", help="Removes watermark", action="store_true")

		# parses the arguments
		args = parser.parse_args()

		input_path, output_path = args.input, args.output
		watermark = not args.no_watermark

		# check if the input folder exists
		if not os.path.exists(input_path):
				raise Exception("Given input folder doesn't exists")

		# user enters the path of the folder and all the images inside it are fetched
		all_files = []
		for path, name, filenames in os.walk(input_path):
				all_files = filenames

		# filtering only image files
		valid_extensions = ["png", "jpg", "jpeg"]
		all_files = [f for f in all_files if f.split(".")[-1] in valid_extensions]

		if len(all_files) == 0:
				raise Exception(
						"The folder is empty or, the folder doesn't contains valid .png or .jpg or .jpeg file")

		print(f"Found {len(all_files)} image files\n")

		# process each of the file individually and store it in temp folder
		# for path in all_files:
		# 	main(os.path.join(input_path, path), save_path=f"./assets/temp/{path.split('/')[-1]}")

		# add the input for the effects here; and the user should be able to choose one of the option; try it or loop it through CLI
		effect_id = None
		while True:
				print("Select one of the effects for the images:")

				for i, effect in enumerate(EFFECTS.keys()):
						print(f"\t{i}. {effect}")
				print(f"\t{len(EFFECTS.keys())}. No effects")

				effect_id = int(input("Enter an ID of effect: "))
				if 0 > effect_id or effect_id > len(EFFECTS.keys()):
						print("The effect id is out of range. Please try again.\n")
				else:
						print(f"You have selected {list(EFFECTS.keys())[effect_id]}\n")
						break

		# update the temp
		if not effect_id == len(EFFECTS.keys()):
				for path in all_files:
						temp_path = os.path.join("./assets/temp", path)

						image = cv.imread(temp_path)
						dst = EFFECTS[list(EFFECTS.keys())[effect_id]](image)
						cv.imwrite(temp_path, dst)
				print("Completed adding effects\n")

		# apply the watermark if --no-watermark not present
		if watermark:
				for path in all_files:
						temp_path = os.path.join("./assets/temp", path)

						image = cv.imread(temp_path)
						draw_watermark_logo(image, size=10)

						cv.imwrite(temp_path, image)
				print("Added watermark to the image\n")

		# arrange everything in one PDF and export as a single PDF with given name
		doc = fitz.open()

		for path in all_files:
				temp_path = os.path.join("./assets/temp", path)
				img = fitz.open(temp_path)
				pdf_bytes = img.convert_to_pdf()

				# read image as pdf
				img_pdf = fitz.open("pdf", pdf_bytes)
				page = doc.new_page(width=img[0].rect.width, height=img[0].rect.height)

				# placing image in the pdf page
				page.show_pdf_page(img[0].rect, img_pdf, 0)
			
		doc.save(output_path)
		doc.close()
		print("Saved pdf successfully")

