import cv2
from cvzone.HandTrackingModule import HandDetector

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

detector = HandDetector(detectionCon=0.8, maxHands=1)

keys = [
    ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
    ["A", "S", "D", "F", "G", "H", "J", "K", "L", ";" ],
    ["Z", "X", "C", "V", "B", "N", "M", ",", ".", "/"]
]

finalText = ""
click_active = False

# Your original colors (unchanged)
KEY_COLOR = (50, 50, 50)
HOVER_COLOR = (100, 100, 100)
CLICK_COLOR = (0, 175, 175)
PANEL_COLOR = (30, 30, 30)
TEXT_COLOR = (255, 255, 255)
BACKSPACE_COLOR = (180, 30, 30)        # Red for Backspace (normal)
BACKSPACE_HOVER = (200, 50, 50)        # Lighter red on hover
BACKSPACE_CLICK = (255, 80, 80)        # Bright red on click

class Button:
    def __init__(self, pos, text, size=[85, 85]):
        self.pos = pos
        self.size = size
        self.text = text

    def draw(self, img, color=KEY_COLOR):
        x, y = self.pos
        w, h = self.size
        cv2.rectangle(img, (x, y), (x + w, y + h), color, cv2.FILLED)
        cv2.putText(img, self.text, (x + 20, y + 65),
                    cv2.FONT_HERSHEY_PLAIN, 4, TEXT_COLOR, 4)
        return img  # Optional: return img for chaining

# Create normal letter buttons
buttonList = []
for i, row in enumerate(keys):
    for j, key in enumerate(row):
        x = 100 * j + 50
        y = 100 * i + 150
        buttonList.append(Button([x, y], key))

# Add large Backspace button (right side, spans row 1 and 2 height)
backspace_button = Button(pos=[1050, 250], text="BACK", size=[190, 100])  # Tall button

while True:
    success, img = cap.read()
    if not success:
        break
    img = cv2.flip(img, 1)

    hands, img = detector.findHands(img, draw=True)
    lmList = hands[0]["lmList"] if hands else []

    # Draw all letter keys (default color)
    for button in buttonList:
        button.draw(img, KEY_COLOR)

    # Draw Backspace button (default red)
    backspace_button.draw(img, BACKSPACE_COLOR)

    if lmList:
        fx, fy = lmList[8][0], lmList[8][1]  # Index finger tip
        distance = detector.findDistance(lmList[8][:2], lmList[12][:2])[0] if len(lmList) > 12 else 100

        # Check regular keys
        for button in buttonList:
            x, y = button.pos
            w, h = button.size
            if x < fx < x + w and y < fy < y + h:
                button.draw(img, HOVER_COLOR)
                if distance < 40 and not click_active:
                    button.draw(img, CLICK_COLOR)
                    finalText += button.text
                    click_active = True
                    cv2.waitKey(200)
                elif distance >= 40:
                    click_active = False

        # Check Backspace button
        bx, by = backspace_button.pos
        bw, bh = backspace_button.size
        if bx < fx < bx + bw and by < fy < by + bh:
            backspace_button.draw(img, BACKSPACE_HOVER)
            if distance < 40 and not click_active:
                backspace_button.draw(img, BACKSPACE_CLICK)
                if finalText:
                    finalText = finalText[:-1]
                click_active = True
                cv2.waitKey(200)
            elif distance >= 40:
                click_active = False

        # Reset click state when fingers are apart
        if distance >= 40:
            click_active = False

    # Output panel (top bar)
    cv2.rectangle(img, (50, 50), (1230, 130), PANEL_COLOR, cv2.FILLED)
    cv2.rectangle(img, (50, 50), (1230, 130), CLICK_COLOR, 4)
    display_text = finalText if finalText else "Start typing..."
    cv2.putText(img, display_text, (70, 105),
                cv2.FONT_HERSHEY_PLAIN, 3.5, TEXT_COLOR, 4)

    cv2.imshow("Virtual Keyboard", img)
    k = cv2.waitKey(1) & 0xFF
    if k == ord('q'):
        break
    if k == ord('c'):
        finalText = ""
    if k == 8:  # Physical keyboard backspace also works
        if finalText:
            finalText = finalText[:-1]

cap.release()
cv2.destroyAllWindows()