import mss
import numpy as np
from PIL import Image

from config.settings import (
    DARK_THRESHOLD,
    OBSTACLE_PIXEL_COUNT,
    SCAN_LEFT,
    SCAN_RIGHT,
    SCAN_TOP_OFFSET,
    SCAN_BOTTOM_OFFSET
)


class ObstacleDetector:

    def __init__(self):
        self.sct = mss.mss()
        self.ground_y = None

    def screenshot(self):
        monitor = self.sct.monitors[1]
        image = np.array(self.sct.grab(monitor))
        return image[:, :, :3]

    def calibrate_ground(self):
        image = self.screenshot()

        height, width, _ = image.shape

        dark_pixels = np.all(image < DARK_THRESHOLD, axis=2)

        for y in range(int(height * 0.55), int(height * 0.90)):
            dark_count = np.sum(dark_pixels[y, :])

            if dark_count > width * 0.5:
                self.ground_y = y
                print(f"Ground found at y={self.ground_y}")
                return

        raise Exception("Could not find ground line.")

    def detect_obstacle(self):
        if self.ground_y is None:
            self.calibrate_ground()

        top = self.ground_y + SCAN_TOP_OFFSET
        bottom = self.ground_y + SCAN_BOTTOM_OFFSET

        monitor = {
            "left": SCAN_LEFT,
            "top": top,
            "width": SCAN_RIGHT - SCAN_LEFT,
            "height": bottom - top
        }

        image = np.array(self.sct.grab(monitor))
        image = image[:, :, :3]
        Image.fromarray(image).save("current_scan.png")

        dark_pixels = np.all(image < DARK_THRESHOLD, axis=2)
        dark_count = np.sum(dark_pixels)

        print(f"Dark Pixels: {dark_count}")

        return dark_count > OBSTACLE_PIXEL_COUNT

