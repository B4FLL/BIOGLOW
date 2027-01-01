from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

# ==========================================
# GRAND TREE
# ==========================================
# This run does the Grand Tree mission.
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
robot.use_gyro(False)

# ---- START ----
# Starting position: TUNE (write the mat position and heading here)

# 1. Drive to the Grand Tree
right_motor.run_angle(300, 20)
robot.settings(straight_speed=1000, straight_acceleration=1000, turn_rate=100, turn_acceleration=100)
robot.straight(325)            # TUNE: distance toward the Grand Tree
robot.turn(45)
robot.straight(441)
robot.turn(-44)
robot.settings(straight_speed=300, straight_acceleration=300, turn_rate=100, turn_acceleration=100)
robot.straight(280) 
robot.straight(-180) 
robot.straight(280) 
right_motor.run_angle(300, 40)
#robot.straight(-70)
#robot.straight(10)
robot.turn(50)
right_motor.run_angle(-300, 40)
robot.settings(straight_speed=1000, straight_acceleration=1000, turn_rate=100, turn_acceleration=100)
robot.straight(-900)



# right_motor.run_angle(300, 90)    # TUNE: motor, speed and angle

# ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
# Date    Robot  Change              Results                   Score
# 12/29/2026   4001    attachment change  1 0
# 1/1/2027   4001    0 0 1 1 0 0
# -------------------------------------------------------------------
