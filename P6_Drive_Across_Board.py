from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

# ==========================================
# P6: DRIVE ACROSS THE BOARD
# ==========================================
# Drives the robot straight across the board. No missions or attachments.
#
# NOTE: The distance marked TUNE is a starting guess and has to be
# measured and tested on the mat.
# ==========================================

#Robot Info

#front left motor wheel - port A
#right motor - port B
#left motor - port F
#front right motor wheel - port E
#color sensor - port D
#color sensor - port C

#standard technic small blue/black wheel_diameter = 56
#old robot axle_track = 95.1
#upgraded wheel diameter wheel_diameter=62.4

# ---- DRIVE MOTORS ----
# Set the positive direction for each motor based on how they're mounted
front_left_wheel = Motor(Port.A, Direction.COUNTERCLOCKWISE)
front_right_wheel = Motor(Port.E, Direction.CLOCKWISE)

# ---- ATTACHMENT MOTORS ----
right_motor = Motor(Port.B)
left_motor = Motor(Port.F)

# ---- DRIVE BASE ----
robot = DriveBase(front_left_wheel, front_right_wheel,
                       wheel_diameter=62.4, axle_track=95.1)

#Turn on Gyro
robot.use_gyro(True)

# ---- START ----
# Starting position: TUNE (write the mat position and heading here)

# Drive across the board
robot.settings(straight_speed=1000,straight_acceleration=200, turn_rate=100, turn_acceleration=100)
robot.straight(2000)


# ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
# Date    Robot  Change              Results               Score
# -------------------------------------------------------------------