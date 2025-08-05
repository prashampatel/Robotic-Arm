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

# Initialize PWM for DOF 0 and DOF 1
p1 = GPIO.PWM(enable1, 100)  # DOF 0
p2 = GPIO.PWM(enable2, 100) # DOF 1

def init_bot():
    p1.start(25)  # Duty cycle for DOF 0
    p2.start(100)  # Duty cycle for DOF 1 (starting at 25% for neutral)
    return p1, p2
    
def turn_right(t, i1, i2):
    print('right')
    GPIO.output(i1, GPIO.HIGH)
    GPIO.output(i2, GPIO.LOW)
    time.sleep(t)
    make_it_stop(i1, i2)
    #time.sleep(1)

def turn_left(t, i1, i2):
    print('left')
    GPIO.output(i1, GPIO.LOW)
    GPIO.output(i2, GPIO.HIGH)
    time.sleep(t)
    make_it_stop(i1, i2)
    #time.sleep(1)

def make_it_stop(i1, i2):
    GPIO.output(i1, GPIO.LOW)
    GPIO.output(i2, GPIO.LOW)

def cleanup():
    p1.stop()
    p2.stop()
    GPIO.cleanup()
    

p1, p2 = init_bot()

#turn_right(0, input3, input4)
turn_left(.5, input3, input4)
time.sleep(.5)
turn_right(.5, input3, input4)
time.sleep(.5)
turn_left(.5, input3, input4)
time.sleep(.5)
turn_right(.5, input3, input4)
time.sleep(.5)

#time.sleep(3)
#turn_left(0.5, input1, input2)
#time.sleep(3)
GPIO.cleanup()


