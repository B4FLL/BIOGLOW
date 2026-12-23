from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

# ==========================================
# RUN 2: FLIP THE ROCK
# ==========================================
# Mission 03 - Flip the Rock (Green slot in A_Main_Program.py)
# Later this run will also do Lucky Leaves (4) and Reaching Roots (5).
#
# NOTE: Every number marked TUNE is a starting guess and has to be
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

# 1. Drive to the rock
robot.settings(straight_speed=1000, straight_acceleration=1000, turn_rate=1000, turn_acceleration=1000)
robot.straight(500)          # TUNE: distance to the rock
robot.turn(0)                # TUNE: angle to face the rock

# 2. Go back to base
                                       # TUNE: how far the arm goes down
robot.straight(-500)                     # TUNE: slide the arm under the rock


# ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
# Date    Robot  Change              Results               Score
# Nov 28  4001   Baseline            1 1 1 1 1 1 1   7/7   (100%)
# -------------------------------------------------------------------