import cv2
import time

from hand_tracker import HandTracker
from mouse_controller import MouseController
from gesture_detector import GestureDetector

from utils import (
    FPS,
    map_coordinates,
    smooth_cursor,
    draw_boundary,
    put_text,
    CAM_WIDTH,
    CAM_HEIGHT,
)

# ----------------------------
# Initialize Webcam
# ----------------------------

cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_HEIGHT)

# ----------------------------
# Initialize Modules
# ----------------------------

tracker = HandTracker()
mouse = MouseController()
gesture = GestureDetector()
fps = FPS()

prev_x = 0
prev_y = 0

# Gesture cooldowns
last_left_click = 0
last_right_click = 0
last_double_click = 0
last_scroll = 0

CLICK_DELAY = 0.5
SCROLL_DELAY = 0.15

# ----------------------------
# Main Loop
# ----------------------------

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    # Detect Hands
    tracker.findHands(frame)

    lmList = tracker.findPosition(frame)

    draw_boundary(frame)

    if len(lmList) != 0:

        fingers = tracker.fingersUp(lmList)

        # ==========================
        # MOVE MOUSE
        # ==========================

        if gesture.is_move(fingers):

            x = lmList[8][1]
            y = lmList[8][2]

            screen_x, screen_y = map_coordinates(x, y)

            smooth_x, smooth_y = smooth_cursor(
                prev_x,
                prev_y,
                screen_x,
                screen_y
            )

            mouse.move(smooth_x, smooth_y)

            prev_x = smooth_x
            prev_y = smooth_y

            cv2.circle(frame, (x, y), 12, (0, 255, 0), cv2.FILLED)

            put_text(frame, "MOVE", 10, 30)

        # ==========================
        # LEFT CLICK
        # ==========================

        current = time.time()

        if gesture.is_left_click(lmList):

            if current - last_left_click > CLICK_DELAY:

                mouse.left_click()

                last_left_click = current

                put_text(frame, "LEFT CLICK", 10, 60)

        # ==========================
        # RIGHT CLICK
        # ==========================

        if gesture.is_right_click(lmList):

            if current - last_right_click > CLICK_DELAY:

                mouse.right_click()

                last_right_click = current

                put_text(frame, "RIGHT CLICK", 10, 90)

        # ==========================
        # DOUBLE CLICK
        # ==========================

        if gesture.is_double_click(lmList):

            if current - last_double_click > CLICK_DELAY:

                mouse.double_click()

                last_double_click = current

                put_text(frame, "DOUBLE CLICK", 10, 120)

        # ==========================
        # DRAG
        # ==========================

        if gesture.is_drag(fingers):

            mouse.start_drag()

            put_text(frame, "DRAG", 10, 150)

        else:
            mouse.stop_drag()

        # ==========================
        # SCROLL
        # ==========================

        if gesture.is_scroll(fingers):

            if current - last_scroll > SCROLL_DELAY:

                direction = gesture.scroll_direction(lmList)

                if direction == "UP":
                    mouse.scroll_up()
                    put_text(frame, "SCROLL UP", 10, 180)

                elif direction == "DOWN":
                    mouse.scroll_down()
                    put_text(frame, "SCROLL DOWN", 10, 180)

                last_scroll = current

        # ==========================
        # SCREENSHOT
        # ==========================

        if gesture.is_screenshot(fingers):

            mouse.screenshot()

            put_text(frame, "SCREENSHOT", 10, 210)

    # ==========================
    # FPS
    # ==========================

    current_fps = fps.get_fps()

    put_text(
        frame,
        f"FPS : {current_fps}",
        480,
        30
    )

    cv2.imshow("Gesture Virtual Mouse", frame)

    key = cv2.waitKey(1)

    if key == ord("q"):
        break

# ----------------------------

cap.release()

cv2.destroyAllWindows()