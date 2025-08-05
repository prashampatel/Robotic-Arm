import time
import tkinter as tk
from tkinter import ttk, PhotoImage
import RPi.GPIO as GPIO
import board
import busio
from adafruit_pca9685 import PCA9685


# Setup for GPIO pins (DOF 0 and DOF 1 control)
input1 = 13  # H-Bridge Input 1 (BCM 13)
input2 = 12  # H-Bridge Input 2 (BCM 12)
enable1 = 14  # PWM enable 1 (BCM 14)

input3 = 19  # H-Bridge Input 3 (BCM 19)
input4 = 16  # H-Bridge Input 4 (BCM 16)
enable2 = 15  # PWM enable 2 (BCM 15)

# Initialize GPIO for H-Bridge and PWM
GPIO.setmode(GPIO.BCM)
GPIO.setup(input1, GPIO.OUT)
GPIO.setup(input2, GPIO.OUT)
GPIO.setup(enable1, GPIO.OUT)
GPIO.setup(input3, GPIO.OUT)
GPIO.setup(input4, GPIO.OUT)
GPIO.setup(enable2, GPIO.OUT)


def init_bot():
    # Initialize PWM for DOF 0 and DOF 1
    p1 = GPIO.PWM(enable1, 100)  # DOF 0 35
    p2 = GPIO.PWM(enable2, 100) # DOF 1
    p1.start(100)  # Duty cycle for DOF 0 50
    p2.start(100)  # Duty cycle for DOF 1 (starting at 25% for neutral)
    return p1#, p2
    
p1 = init_bot()



GPIO.output(input3, GPIO.HIGH)
GPIO.output(input4, GPIO.LOW)
time.sleep(1)
GPIO.output(input3, GPIO.LOW)
GPIO.output(input4, GPIO.LOW)


