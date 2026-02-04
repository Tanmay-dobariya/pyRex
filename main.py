import pyautogui
from PIL import ImageGrab, ImageOps
import time
import numpy as np


replay_btn = (960, 650) 
dino_pos = (750, 670) 


BOX_OFFSET_X = 200 
BOX_Y = 680        
BOX_WIDTH = 60     
BOX_HEIGHT = 50    


def setup_coordinates():
    print("Move your mouse to the desired positions.")
    print("Press Ctrl-C to stop.")
    try:
        while True:
            x, y = pyautogui.position()
            print(f"X: {x} Y: {y}", end="\r")
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("\nDone.")

def restart_game():
    pyautogui.click(replay_btn)
    time.sleep(0.5)

def image_grab_test(bbox):
    image = ImageGrab.grab(bbox)
    gray_image = ImageOps.grayscale(image)
    a = np.array(gray_image.getcolors())
    return a.sum()

import sys

def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--setup':
        setup_coordinates()
        return

    print("--- T-Rex Bot ---")
    print("Usage: python main.py [--setup]")
    print("Run with --setup to see mouse coordinates to configure the script.")
    print("Starting Bot in 3 seconds... Switch to Chrome!")
    time.sleep(3)
    
    base_x = 250
    base_y = 350
    width = 100
    height = 50
    
    box = (base_x, base_y, base_x + width, base_y + height) 
    
    print(f"Monitoring Region: {box}")
    print("Press Ctrl-C to stop.")
    
    while True:
        try:
            image = ImageGrab.grab(box)
        except Exception as e:
            print(f"Error capturing screen: {e}")
            break
            
        gray_image = ImageOps.grayscale(image)
        a = np.array(gray_image.getcolors())
        
        s = np.sum(np.array(gray_image))
        
        max_val = 255 * width * height
        

        if s < max_val - 3000: 
            print("Jump!")
            pyautogui.press('space')
            time.sleep(0.05) 
            
if __name__ == "__main__":
    main()
