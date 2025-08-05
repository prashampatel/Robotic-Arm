import time
import board
import busio
from adafruit_pca9685 import PCA9685  # Correct import

# Create the I2C bus and instantiate the PCA9685 object
i2c = busio.I2C(board.SCL, board.SDA)
pca = PCA9685(i2c)  # Correct initialization
pca.frequency = 50  # Set the frequency to 50Hz (common for servos)

# Define different min/max angle for each servo channel
servo_ranges = {
    2: {'min': 0, 'max': 120},  # Servo on channel 2 (0° to 120°)
    3: {'min': 0, 'max': 95},   # Servo on channel 3 (0° to 95°)
    4: {'min': 0, 'max': 320},  # Servo on channel 4 (0° to 320°)
    5: {'min': 0, 'max': 60},   # Servo on channel 5 (0° to 60°)
}

# Setup for GPIO pins (DOF 0 and DOF 1 control)
input1 = 13  # H-Bridge Input 1 (BCM 13)
input2 = 12  # H-Bridge Input 2 (BCM 12)
enable1 = 14  # PWM enable 1 (BCM 14)

input3 = 19  # H-Bridge Input 3 (BCM 19)
input4 = 16  # H-Bridge Input 4 (BCM 16)
enable2 = 15  # PWM enable 2 (BCM 15)

def angle_to_pulse_width(angle, min_angle, max_angle):
    """
    Convert angle to pulse width for the servo.
    The servo operates on a pulse width between 1ms and 2ms.
    """
    # Ensure angle is within the range
    angle = max(min(angle, max_angle), min_angle)
    
    # Map the angle to a pulse width between 1ms and 2ms
    pulse = 1 + ((angle - min_angle) / (max_angle - min_angle)) * (2 - 1)
    
    # Map pulse width (1ms to 2ms) to duty cycle (0 to 65535)
    duty_cycle = int(pulse * 65535 / 20)  # 20ms period (50Hz frequency)
    return duty_cycle

def set_servo_position(channel, angle):
    """
    Set the servo on the specified channel to the given angle (within the servo's min/max).
    """
    min_angle = servo_ranges[channel]['min']
    max_angle = servo_ranges[channel]['max']
    
    # Convert angle to pulse width (duty cycle)
    duty_cycle = angle_to_pulse_width(angle, min_angle, max_angle)
    
    # Set the PWM for the servo at the given channel
    pca.channels[channel].duty_cycle = duty_cycle
    print(f"Servo on channel {channel} set to angle {angle}°")

def print_ui():
    """
    Prints the user interface for controlling the servos.
    """
    print("\nServo Control - Adjust servo positions")
    print("Commands:")
    print("q  - Quit")
    print("m  - Move Servo to Min Position")
    print("M  - Move Servo to Max Position")
    print("p  - Move Servo to a custom position (enter position after p)")
    print("Example: p 50\n")
    print("Enter your command:")

def main():
    """
    Main loop for interacting with the servos.
    """
    while True:
        print_ui()
        command = input()

        if command == 'q':
            print("Exiting...")
            break
        elif command == 'm':
            # Move to min position
            channel = int(input("Enter the servo channel (2, 3, 4, 5): "))
            set_servo_position(channel, servo_ranges[channel]['min'])
        elif command == 'M':
            # Move to max position
            channel = int(input("Enter the servo channel (2, 3, 4, 5): "))
            set_servo_position(channel, servo_ranges[channel]['max'])
        elif command.startswith('p'):
            try:
                # Move to a custom position
                channel = int(input("Enter the servo channel (2, 3, 4, 5): "))
                position = int(input(f"Enter a position between {servo_ranges[channel]['min']} and {servo_ranges[channel]['max']}: "))
                set_servo_position(channel, position)
            except ValueError:
                print("Invalid input. Please enter valid numbers.")
        else:
            print("Unknown command. Please try again.")

# Run the main program
main()

# Optionally, you can stop the PCA9685 instance here (not necessary for most use cases)
# pca.deinit()
