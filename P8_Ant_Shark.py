from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

# ==========================================
# P8: ANT AND SHARK (placeholder - copy of Grand Tree route)
# ==========================================
# This run will do the Ant and Shark missions.
#
# NOTE: Every line marked TUNE is a placeholder. Enter values that you
# have measured and tested on the mat.
# ==========================================

# ==========================================
# ROBOT INFO
# ==========================================
# Left wheel motor          : Port A (COUNTERCLOCKWISE)
# Right wheel motor         : Port E (CLOCKWISE)
# Right motor               : Port B
# Left motor                : Port F
# Color sensor (bottom)     : Port D - line following (not implemented)
# Color sensor (top)        : Port C - mission select by lego color (not implemented)
#
# Wheel diameter  : 62.4 mm
# Axle track      : 108.204 mm

# ---- DRIVE MOTORS ----
# Set the positive direction for each motor based on how they're mounted
front_left_wheel = Motor(Port.A, Direction.COUNTERCLOCKWISE)
front_right_wheel = Motor(Port.E, Direction.CLOCKWISE)

# ---- ATTACHMENT MOTORS ----
right_motor = Motor(Port.F)
left_motor = Motor(Port.B)

# ---- DRIVE BASE ----
robot = DriveBase(front_left_wheel, front_right_wheel,
                       wheel_diameter=62.4, axle_track=95.1)

#Turn on Gyro
robot.use_gyro(True)

# ---- START ----
# Starting position: TUNE (write the mat position and heading here)

# 1. Drive to the Ant / Shark (placeholder)
robot.straight(725)            # TUNE: distance toward the Ant / Shark
robot.turn(-35)  
robot.settings(straight_speed=900, straight_acceleration=200, turn_rate=100, turn_acceleration=100)
robot.straight(75)            # TUNE: final approach
robot.settings(straight_speed=300, straight_acceleration=200, turn_rate=100, turn_acceleration=100)
robot.straight(125)  
# 2. Do the mission with the attachment
# right_motor.run_angle(300, 90)    # TUNE: motor, speed and angle

# 3. Back away
robot.straight(-225)            # TUNE: negative number backs up

# 4. Return to base
robot.turn(45)                # TUNE: face home
robot.straight(-650)            # TUNE: drive back to base

# ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
# Date    Robot  Change              Results                   Score
#
# -------------------------------------------------------------------
