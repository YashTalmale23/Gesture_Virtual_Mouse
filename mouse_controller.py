import pyautogui
import time


class MouseController:
    def __init__(self):
        # Previous cursor position (for smoothing)
        self.prev_x = 0
        self.prev_y = 0

        # Drag state
        self.dragging = False

        # Screenshot cooldown
        self.last_screenshot = 0

        # Prevent PyAutoGUI fail-safe exception
        pyautogui.FAILSAFE = False

    # -------------------------------
    # Mouse Movement
    # -------------------------------

    def move(self, x, y):
        pyautogui.moveTo(x, y)

    # -------------------------------
    # Left Click
    # -------------------------------

    def left_click(self):
        pyautogui.click()

    # -------------------------------
    # Right Click
    # -------------------------------

    def right_click(self):
        pyautogui.rightClick()

    # -------------------------------
    # Double Click
    # -------------------------------

    def double_click(self):
        pyautogui.doubleClick()

    # -------------------------------
    # Drag Start
    # -------------------------------

    def start_drag(self):

        if not self.dragging:
            pyautogui.mouseDown()
            self.dragging = True

    # -------------------------------
    # Drag Stop
    # -------------------------------

    def stop_drag(self):

        if self.dragging:
            pyautogui.mouseUp()
            self.dragging = False

    # -------------------------------
    # Scroll
    # -------------------------------

    def scroll_up(self):
        pyautogui.scroll(300)

    def scroll_down(self):
        pyautogui.scroll(-300)

    # -------------------------------
    # Screenshot
    # -------------------------------

    def screenshot(self):

        current = time.time()

        # Prevent multiple screenshots in 2 seconds
        if current - self.last_screenshot < 2:
            return

        filename = f"screenshot_{int(current)}.png"

        pyautogui.screenshot(filename)

        print(f"[INFO] Screenshot Saved: {filename}")

        self.last_screenshot = current