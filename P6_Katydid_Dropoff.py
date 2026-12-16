from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

# ==========================================
# P6: KATYDID DROPOFF
# ==========================================
# Carries the katydid to its dropoff spot, releases it, and backs away.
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

robot.settings(straight_speed=1000, straight_acceleration=200, turn_rate=100, turn_acceleration=100)

# 1. Drive to the katydid dropoff area
robot.straight(750)                      # TUNE: distance to the dropoff spot
robot.turn(-47)                           # TUNE: angle to face the dropoff
robot.straight(125) 
robot.straight(-125)
robot.turn(47) 
robot.straight(-750)



# 2. Lower the arm / release the katydid
# left_motor.run_angle(800, -180)          # TUNE: angle to release the katydid
# robot.straight(100)                      # TUNE: push it into place
# left_motor.run_angle(800, 180)           # TUNE: raise the arm back up

# 3. Back away so the robot isn't touching it, then head home
# robot.straight(-100)                     # TUNE: back off
# robot.turn(-45)                          # TUNE: face home
# robot.settings(straight_speed=800)
# robot.straight(-600)                     # TUNE: drive back to base


# ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
# Date    Robot  Change              Results               Score
# -------------------------------------------------------------------