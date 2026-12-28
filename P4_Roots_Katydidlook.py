from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

# ==========================================
# RUN 3: EXTRA KATYDID + REACHING ROOTS
# ==========================================
# This run does 2 missions in one route:
#   1. Reaching Roots (Mission 05) : flip the roots
#   2. Extra Katydid
#
# NOTE: Every number marked TUNE is a starting guess and has to be
# measured and tested on the mat.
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

# ---- PART 1: REACHING ROOTS (flip the roots) ----
# 1. Drive to the roots
robot.settings(straight_speed=1000, straight_acceleration=500, turn_rate=100, turn_acceleration=100)
robot.straight(1000)
right_motor.run_angle(1000, 1250)
right_motor.run_angle(800, -800, wait=False)   # start right motor, don't wait
left_motor.run_angle(200, -400, wait=False)     # start left motor right away, don't wait
while not (right_motor.done() and left_motor.done()):   # wait until both are finished
    wait(10)
 # TUNE: angle toward the roots
 # start left motor right away, don't wait
# TUNE: distance to the roots

# 2. Flip the roots with the front arm   # TUNE: lower the arm under the roots
# right_motor.run_angle(300, 70)
# robot.straight(70)
# robot.turn(-35)
# right_motor.run_angle(800, -180)
# right_motor.run_angle(800, 90)
# robot.straight(25)  # TUNE: lift fast to flip them
# TUNE: back away from the roots
# ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
# Date    Robot  Change              Results                   Score
# nov 28  4001   inital test         1 1 1 1 1                  5/5 100%
# -------------------------------------------------------------------
# ---- PART 2: EXTRA KATYDID ----
# 3. Drive from the roots to the katydid
# robot.straight(-105)  
# robot.turn(-47)
# right_motor.run_angle(800, -180) 
# left_motor.run_angle(800, -275) 
# robot.straight(250) 
# left_motor.run_angle(800, 90)           # TUNE: angle to face the katydid                     # TUNE: distance to the katydid
# robot.straight(-250) 
# robot.turn(60)
# robot.settings(straight_speed=400, straight_acceleration=200, turn_rate=100, turn_acceleration=100)
# robot.straight(-800) 
# 4. Push / drop off the katydid
# robot.straight(50)           # TUNE: push it into place
# robot.straight(-50)          # back off so the robot isn't touching it

# 5. Go back to base
# robot.turn(0)                # TUNE: face home
# robot.straight(-800)         # TUNE: drive back to base

# ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
# Date    Robot  Change              Results                   Score
# nov 27 4001   inital test          1 1 1 1 1                        5/5 100%
#  nov 28 4001  inital test          1                  5/5 100%
# -------------------------------------------------------------------