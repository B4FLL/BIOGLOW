# ==========================================
# RUN 4: EXTRA KATYDID + REACHING ROOTS
# ==========================================
# This run does 2 missions in one route:
#   1. Reaching Roots (Mission 05) : flip the roots
#   2. Extra Katydid
#
# ROBOT INFO
# (Motors and drive base are set up in A_Main_Program.py and passed into run())
#
# Right motor               : Port B
# Left motor                : Port F
#
# MOTOR NOTE: the old P4_Katydid_Roots.py had the two attachment motors
# swapped (its "right_motor" was Port F). The names below are converted to
# match A_Main_Program.py, so the robot does exactly the same thing:
#   old right_motor (Port F) -> left_motor here
#   old left_motor  (Port B) -> right_motor here
#
# NOTE: Every number marked TUNE is a starting guess and has to be
# measured and tested on the mat.
# ==========================================

from pybricks.tools import wait, StopWatch
from pybricks.parameters import Stop

def run(robot, right_motor, left_motor):
    # ---- PART 1: REACHING ROOTS (flip the roots) ----
    # 1. Drive to the roots
    left_motor.run_angle(300, -160)
    robot.straight(750)
    robot.turn(30)                # TUNE: angle toward the roots
    # TUNE: distance to the roots

    # 2. Flip the roots with the front arm   # TUNE: lower the arm under the roots
    left_motor.run_angle(300, 70)
    robot.straight(70)
    robot.turn(-35)
    left_motor.run_angle(800, -180)
    left_motor.run_angle(800, 90)
    robot.straight(25)  # TUNE: lift fast to flip them
    # TUNE: back away from the roots

    # ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
    # Date    Robot  Change              Results                   Score
    # nov 28  4001   inital test         1 1 1 1 1                  5/5 100%
    # -------------------------------------------------------------------

    # ---- PART 2: EXTRA KATYDID ----
    # 3. Drive from the roots to the katydid
    robot.straight(-105)
    robot.turn(-47)
    left_motor.run_angle(800, -180)
    right_motor.run_angle(800, -275)
    robot.straight(250)
    right_motor.run_angle(800, 90)           # TUNE: angle to face the katydid
    robot.straight(-250)
    robot.turn(60)
    robot.settings(straight_speed=400, straight_acceleration=200, turn_rate=100, turn_acceleration=100)
    robot.straight(-800)

    # ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
    # Date    Robot  Change              Results                   Score
    # nov 27 4001   inital test          1 1 1 1 1                        5/5 100%
    #  nov 28 4001  inital test          1                  5/5 100%
    # -------------------------------------------------------------------
