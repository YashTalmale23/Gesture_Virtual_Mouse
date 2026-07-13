import cv2
import math
import time
import pyautogui

# Get screen resolution
SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()

# Camera Resolution
CAM_WIDTH = 640
CAM_HEIGHT = 480

# Frame Reduction
FRAME_MARGIN = 100

# Smoothening factor
SMOOTHENING = 7

# Colors (BGR)
GREEN = (0, 255, 0)
RED = (0, 0, 255)
BLUE = (255, 0, 0)
YELLOW = (0, 255, 255)
PURPLE = (255, 0, 255)
WHITE = (255, 255, 255)


class FPS:
    """
    Calculates Frames Per Second
    """

    def __init__(self):
        self.prev_time = time.time()

    def get_fps(self):
        current_time = time.time()

        fps = 1 / (current_time - self.prev_time)

        self.prev_time = current_time

        return int(fps)


def map_coordinates(x, y):
    """
    Convert camera coordinates to screen coordinates.
    """

    screen_x = int(
        (x - FRAME_MARGIN)
        * SCREEN_WIDTH
        / (CAM_WIDTH - 2 * FRAME_MARGIN)
    )

    screen_y = int(
        (y - FRAME_MARGIN)
        * SCREEN_HEIGHT
        / (CAM_HEIGHT - 2 * FRAME_MARGIN)
    )

    screen_x = max(0, min(screen_x, SCREEN_WIDTH))
    screen_y = max(0, min(screen_y, SCREEN_HEIGHT))

    return screen_x, screen_y


def smooth_cursor(previous_x, previous_y,
                  current_x, current_y):
    """
    Smooth cursor movement.
    """

    x = previous_x + (current_x - previous_x) / SMOOTHENING
    y = previous_y + (current_y - previous_y) / SMOOTHENING

    return x, y


def distance(p1, p2):
    """
    Euclidean distance between two points.
    """

    return math.hypot(
        p2[0] - p1[0],
        p2[1] - p1[1]
    )


def draw_boundary(frame):
    """
    Draw active mouse region.
    """

    cv2.rectangle(
        frame,
        (FRAME_MARGIN, FRAME_MARGIN),
        (CAM_WIDTH - FRAME_MARGIN,
         CAM_HEIGHT - FRAME_MARGIN),
        GREEN,
        2
    )


def put_text(frame, text, x, y,
             color=WHITE,
             scale=0.8,
             thickness=2):
    """
    Draw text on frame.
    """

    cv2.putText(
        frame,
        text,
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        scale,
        color,
        thickness
    )