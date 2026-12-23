from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

# ==========================================
# RUN 1: DRONE SURVEY
# ==========================================
# This run scores 1 mission:
#   - Drone Survey    (Mission 01) : Drone no longer touching the mat        = 20 pts
#       Bonus: LiDAR map completely flipped over AND scan marker
#              at least partly in the survey area                         = +10 pts
#
# Exploding Seeds (Mission 02) is its own program: P5_Exploding_Seeds.py
#
# NOTE: The movements below still need to be re-tuned for the Drone Survey model.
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

# Starting position (211, 53), east (89.3°)
#Drive Straight to the first mission (Drone Survey)
robot.settings(straight_speed=1000, straight_acceleration=1000, turn_rate=1000, turn_acceleration=1000)
robot.straight(775) #875 
robot.turn(-26.2)
robot.straight(30)
robot.turn(5)
robot.straight(85)
robot.turn(-75)
robot.turn(75)
robot.straight(-780) 
right_motor.run_angle(500, -180, wait=False)  # start the arm, don't wait for it to finish

# ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
# Date    Robot  Change              Results                   Score
# Nov 18  4001   Baseline            1 1 0 1 0 0 0 0 0 1 1 0    5/12  (42%)
# Nov 18  4003   Baseline            1 1 0 0 0 0 0 0 1 1 1 0    5/12  (42%)
# Nov 27  4001   T1: Adjusted turn   1 1 1 1 1 0 1 1 1 1 0 1   10/12  (83%)
# Nov 27  4001   T2: Attachment fix   
# Dec 2   4001   Change to the code  1                            -/12
# -------------------------------------------------------------------

