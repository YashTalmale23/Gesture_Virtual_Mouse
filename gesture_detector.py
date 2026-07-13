from math import hypot


class GestureDetector:
    """
    Detects gestures using MediaPipe hand landmarks.

    Landmark IDs:
    Thumb Tip      -> 4
    Index Tip      -> 8
    Middle Tip     -> 12
    Ring Tip       -> 16
    Pinky Tip      -> 20
    """

    def __init__(self):

        # Distance thresholds (pixels)
        self.CLICK_DISTANCE = 35
        self.DOUBLE_CLICK_DISTANCE = 35
        self.RIGHT_CLICK_DISTANCE = 35
        self.SCROLL_DISTANCE = 45

    # -------------------------------------------------

    def distance(self, p1, p2):

        return hypot(
            p2[0] - p1[0],
            p2[1] - p1[1]
        )

    # -------------------------------------------------

    def is_left_click(self, lmList):

        """
        Thumb + Index
        """

        if len(lmList) == 0:
            return False

        thumb = (lmList[4][1], lmList[4][2])
        index = (lmList[8][1], lmList[8][2])

        return self.distance(thumb, index) < self.CLICK_DISTANCE

    # -------------------------------------------------

    def is_right_click(self, lmList):

        """
        Thumb + Middle
        """

        if len(lmList) == 0:
            return False

        thumb = (lmList[4][1], lmList[4][2])
        middle = (lmList[12][1], lmList[12][2])

        return self.distance(thumb, middle) < self.RIGHT_CLICK_DISTANCE

    # -------------------------------------------------

    def is_double_click(self, lmList):

        """
        Thumb + Ring
        """

        if len(lmList) == 0:
            return False

        thumb = (lmList[4][1], lmList[4][2])
        ring = (lmList[16][1], lmList[16][2])

        return self.distance(thumb, ring) < self.DOUBLE_CLICK_DISTANCE

    # -------------------------------------------------

    def is_drag(self, fingers):

        """
        Closed fist
        """

        return fingers == [0, 0, 0, 0, 0]

    # -------------------------------------------------

    def is_move(self, fingers):

        """
        Only index finger is up.
        """

        return fingers == [0, 1, 0, 0, 0]

    # -------------------------------------------------

    def is_scroll(self, fingers):

        """
        Index + Middle finger.
        """

        return fingers == [0, 1, 1, 0, 0]

    # -------------------------------------------------

    def scroll_direction(self, lmList):

        """
        Decide scroll direction based on index finger.

        Index finger higher → Scroll Up
        Index finger lower → Scroll Down
        """

        if len(lmList) == 0:
            return None

        index_tip = lmList[8][2]
        wrist = lmList[0][2]

        if index_tip < wrist - 60:
            return "UP"

        elif index_tip > wrist + 60:
            return "DOWN"

        return None

    # -------------------------------------------------

    def is_screenshot(self, fingers):

        """
        All fingers up.
        """

        return fingers == [1, 1, 1, 1, 1]