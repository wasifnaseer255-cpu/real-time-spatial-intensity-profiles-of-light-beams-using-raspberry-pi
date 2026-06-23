#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Mar 21 10:19:21 2025

@author: johhowell
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
from picamera2 import Picamera2
import time
from datetime import datetime

# Initialize the camera
picam2 = Picamera2()
picam2.configure(picam2.create_still_configuration())
picam2.start()

# Function to display and save the beam profile
def display_beam_profile(image, save_path=None):
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Intensity profiles
    horizontal_profile = np.mean(gray, axis=0)
    vertical_profile = np.mean(gray, axis=1)

    # Normalize profiles for better visualization
    horizontal_profile = (horizontal_profile / np.max(horizontal_profile)) * gray.shape[0]
    vertical_profile = (vertical_profile / np.max(vertical_profile)) * gray.shape[1]

    # Display the intensity image
    plt.imshow(gray, cmap='inferno')

    # Overlay horizontal profile
    plt.plot(horizontal_profile, color='blue', label='Horizontal Profile')

    # Overlay vertical profile (rotated for correct orientation)
    plt.plot(vertical_profile[::-1], np.arange(len(vertical_profile)), color='red', label='Vertical Profile')

    # On-screen instructions
    plt.text(10, 30, "Press 's' to Save | Press 'q' to Quit", 
             color='white', fontsize=12, bbox={'facecolor': 'black', 'pad': 5})

    plt.legend()
    plt.axis('off')  # Hide axes for cleaner visualization

    # Save the Matplotlib image if requested
    if save_path:
        plt.savefig(save_path, bbox_inches='tight', pad_inches=0)
        print(f"Image saved as {save_path}")

    plt.pause(1)  # Refresh every second
    plt.clf()

# Continuous capture loop
try:
    while True:
        frame = picam2.capture_array()
        display_beam_profile(frame)

        # Handle keyboard input in Matplotlib
        key = plt.waitforbuttonpress(1)
        if key is not None:
            if key == ord('q'):
                print("Exiting...")
                break
            elif key == ord('s'):
                filename = f"beam_profile_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                display_beam_profile(frame, save_path=filename)

except KeyboardInterrupt:
    print("Beam profiler stopped.")
finally:
    plt.close()
    picam2.stop()
