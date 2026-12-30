
from pathlib import Path
from datetime import datetime
import cv2
import numpy as np


class AirCanvas:
    def __init__(self, width=1280, height=720):
        self.canvas = np.zeros((height, width, 3), dtype=np.uint8)

        # BGR colours
        self.colors = [
            (255, 255, 255),  # White
            (0, 0, 255),      # Red
            (255, 0, 0),      # Blue
            (0, 255, 0),      # Green
            (0, 255, 255),    # Yellow
            (255, 0, 255),    # Purple
        ]

        self.color_names = [
            "WHITE", "RED", "BLUE",
            "GREEN", "YELLOW", "PURPLE"
        ]

        self.color_index = 0
        self.previous = None
        self.eraser_size = 34
        self.brush_size = 8

    def draw(self, x, y, erase=False):
        point = (
            int(x * self.canvas.shape[1]),
            int(y * self.canvas.shape[0])
        )

        # Draw only when previous point exists
        if self.previous is not None:
            color = (0, 0, 0) if erase else self.colors[self.color_index]
            thickness = self.eraser_size if erase else self.brush_size

            cv2.line(
                self.canvas,
                self.previous,
                point,
                color,
                thickness,
                cv2.LINE_AA
            )

        self.previous = point

    # Stop drawing when finger is lifted
    def release(self):
        self.previous = None

    # Clear complete canvas
    def clear(self):
        self.canvas[:] = 0
        self.release()

    # Change colour
    def next_color(self):
        self.color_index = (self.color_index + 1) % len(self.colors)
        self.release()

    def set_color(self, index):
        if 0 <= index < len(self.colors):
            self.color_index = index
            self.release()

    def get_color_name(self):
        return self.color_names[self.color_index]

    # Save drawing
    def save(self, folder="outputs"):
        path = Path(folder)
        path.mkdir(parents=True, exist_ok=True)

        name = path / f"drawing_{datetime.now():%Y%m%d_%H%M%S}.png"

        cv2.imwrite(str(name), self.canvas)
        return name
