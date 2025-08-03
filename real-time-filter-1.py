import cv2
import numpy as np

def increase_brightness(frame, value=30):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)
    v = np.clip(v + value, 0, 255).astype(hsv.dtype)
    
    final_hsv = cv2.merge((h, s, v))
    frame_bright = cv2.cvtColor(final_hsv, cv2.COLOR_HSV2BGR)
    return frame_bright

def rotate_image(frame, angle):
    (h, w) = frame.shape[:2]
    center = (w // 2, h // 2)
    
    M = cv2.getRotationMatrix2D(center, angle, 1.0)
    rotated = cv2.warpAffine(frame, M, (w, h))
    return rotated

cap = cv2.VideoCapture(0)

def bot():
    print("Hello, this is a real-time feed filter bot")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        x, y, w, h = 100, 100, 300, 300#anything u want o add
        roi = frame[y:y+h, x:x+w]
        
       
        rotated_roi = rotate_image(roi, 180)
        bright_roi = increase_brightness(frame ,100)
        
        
        cv2.imshow("Rotated image", rotated_roi)
        cv2.imshow("Brightened feed", bright_roi)
        
        if cv2.waitKey(1) & 0xFF == ord('x'):
            break
            
    cap.release()
    cv2.destroyAllWindows()


bot()
