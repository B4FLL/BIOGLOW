from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

# ==========================================
# RUN 1: DRONE SURVEY + EXPLODING SEEDS
# ==========================================
# This run scores 2 missions in one route:
#   - Drone Survey    (Mission 01) : Drone no longer touching the mat        = 20 pts
#       Bonus: LiDAR map completely flipped over AND scan marker
#              at least partly in the survey area                         = +10 pts
#   - Exploding Seeds (Mission 02) : Each seed no longer touching the stalk  = 10 pts each
#
# NOTE: The movements below are still last season's route and need to be
# re-tuned for the Drone Survey and Exploding Seeds models.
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
robot.straight(825) #875 
robot.turn(-26.2)
# robot.straight(150)
# robot.straight(-60)
# robot.turn(-45)
# robot.turn(30)
# ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
# Date    Robot  Change              Results                   Score
# Nov 18  4001   Baseline            1 1 0 1 0 0 0 0 0 1 1 0    5/12  (42%)
# Nov 18  4003   Baseline            1 1 0 0 0 0 0 0 1 1 1 0    5/12  (42%)
# Nov 27  4001   T1: Adjusted turn   1 1 1 1 1 0 1 1 1 1 0 1   10/12  (83%)
# Nov 27  4001   T2: Attachment fix                               -/12
# -------------------------------------------------------------------

# robot.turn(30) 
# robot.straight(-800) 
# robot.turn(-45)
# robot.straight(450)
# robot.straight(-500)