import pyautogui
import numpy as np
import cv2
import time

resolution = (1920, 1080)
codec = cv2.VideoWriter_fourcc(*"XVID")
filename = "Recording.avi"
fps = 30.0

out = cv2.VideoWriter(filename, codec, fps, resolution)

print("10 saniyelik kayıt başlıyor...")
start_time = time.time()

while True:
    img = pyautogui.screenshot()
    frame = np.array(img)
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    out.write(frame)

    if time.time() - start_time > 10:  # 10 saniye sonra çık
        break

out.release()
cv2.destroyAllWindows()