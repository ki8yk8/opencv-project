import cv2 as cv
from typing import Callable
import numpy as np


def read_and_display(img_path: str, save_path: str = None, window_name: str = "Image display"):
    img = cv.imread(img_path)

    cv.imshow(window_name, img)

    # how long to wait for the user press key: n => n milliseconds
    # 0 means indefinite
    # when any key is pressed before time expires it is stored in k then exits
    k = cv.waitKey(0)

    if k == ord("s") and save_path:
        cv.imwrite(save_path, img)


def capture_and_display_video(video_path: str | int, save_path: str = None, transfromation: Callable[[np.ndarray], np.ndarray] = None, window_name: str = "Video display"):
    # integer means webcam else string means video path
    cap = cv.VideoCapture(video_path)

    # cap.get(<PROP_ID>) can be used to get metadata as
    print("Overview of video;")
    print(f"\t- FPS = {cap.get(cv.CAP_PROP_FPS)}")
    print(f"\t- Frame Count = {cap.get(cv.CAP_PROP_FRAME_COUNT)}")
    print(
        f"\t- Dimension = {cap.get(cv.CAP_PROP_FRAME_WIDTH)}x{cap.get(cv.CAP_PROP_FRAME_HEIGHT)}\n")

    width, height = cap.get(cv.CAP_PROP_FRAME_WIDTH), cap.get(
        cv.CAP_PROP_FRAME_HEIGHT)
    # should not be float but only integer
    width, height = int(width), int(height)

    fourcc, out = None, None
    # to save the video you should use fourcc
    if save_path:
        fourcc = cv.VideoWriter_fourcc(*"mp4v")

        out = cv.VideoWriter(save_path, fourcc, 20.0, (width, height))

    if not cap.isOpened():
        print("Cannot open stream source")
        exit()

    # loop to read the capture frame by frame
    while True:
        ret, frame = cap.read()

        # if frame is read correctly then, ret = True
        if not ret:
            print("Stream has ended")
            break

        # you can manipulate video stream to say;
        if transfromation:
            frame = transfromation(frame)

        # writing the frame
        if out:
            # VideoWriter expects 3 channels so, conversion of gray to BGR
            out.write(frame)

        # displaying the result
        cv.imshow(window_name, frame)

        # wait for 25 ms for user press and if user press q then quit
        if cv.waitKey(25) == ord("q"):
            print("Quit command received")
            break

    # release everything
    if out:
        out.release()
    cap.release()
    cv.destroyAllWindows()


if __name__ == "__main__":
    # read_and_display("./assets/images/sample.jpg", save_path="./op.png")
    def flip_grey_transformation(frame):
        grey_frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        flipped_grey_frame = cv.flip(grey_frame, 0)

        # coverting to 3 channles since VideoWriter needs it
        flipped_grey_frame_3channel = cv.cvtColor(
            flipped_grey_frame, cv.COLOR_GRAY2BGR)

        return flipped_grey_frame_3channel

    capture_and_display_video("./assets/videoes/sample.mp4", transfromation=flip_grey_transformation,
                              save_path="./assets/videoes/sample-flipped-gray.mp4")

    # wait for 2 seconds
    cv.waitKey(2)

    # seeing what is captured
    capture_and_display_video("./assets/videoes/sample-flipped-gray.mp4")
