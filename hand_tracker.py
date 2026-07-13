import cv2
import mediapipe as mp


class HandTracker:
    def __init__(
        self,
        mode=False,
        maxHands=1,
        detectionCon=0.7,
        trackCon=0.7
    ):
        self.mode = mode
        self.maxHands = maxHands
        self.detectionCon = detectionCon
        self.trackCon = trackCon

        self.mpHands = mp.solutions.hands

        self.hands = self.mpHands.Hands(
            static_image_mode=self.mode,
            max_num_hands=self.maxHands,
            min_detection_confidence=self.detectionCon,
            min_tracking_confidence=self.trackCon
        )

        self.mpDraw = mp.solutions.drawing_utils
        self.results = None

    def findHands(self, img, draw=True):
        """
        Detect hands in the image.
        """

        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        self.results = self.hands.process(rgb)

        if self.results.multi_hand_landmarks:

            for handLms in self.results.multi_hand_landmarks:

                if draw:
                    self.mpDraw.draw_landmarks(
                        img,
                        handLms,
                        self.mpHands.HAND_CONNECTIONS
                    )

        return img

    def findPosition(self, img, handNo=0, draw=True):
        """
        Returns list of hand landmarks.

        Each landmark:
        [id, x, y]
        """

        lmList = []

        if self.results.multi_hand_landmarks:

            myHand = self.results.multi_hand_landmarks[handNo]

            h, w, c = img.shape

            for id, lm in enumerate(myHand.landmark):

                cx = int(lm.x * w)
                cy = int(lm.y * h)

                lmList.append([id, cx, cy])

                if draw:
                    cv2.circle(
                        img,
                        (cx, cy),
                        5,
                        (255, 0, 255),
                        cv2.FILLED
                    )

        return lmList

    def fingersUp(self, lmList):
        """
        Returns which fingers are up.

        Order:
        Thumb
        Index
        Middle
        Ring
        Pinky

        Example:
        [0,1,1,0,0]
        """

        if len(lmList) == 0:
            return []

        fingers = []

        tipIds = [4, 8, 12, 16, 20]

        # Thumb

        if lmList[4][1] > lmList[3][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        # Other fingers

        for tip in tipIds[1:]:

            if lmList[tip][2] < lmList[tip - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers

    def findDistance(self, p1, p2, img=None, draw=True):
        """
        Calculate distance between two landmarks.
        """

        x1, y1 = p1
        x2, y2 = p2

        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

        if img is not None and draw:

            cv2.circle(img, (x1, y1), 8, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), 8, (255, 0, 255), cv2.FILLED)

            cv2.line(
                img,
                (x1, y1),
                (x2, y2),
                (255, 0, 255),
                3
            )

            cv2.circle(
                img,
                (cx, cy),
                8,
                (0, 255, 0),
                cv2.FILLED
            )

        return length, img