# ==========================================
# RUN 6: KATYDID DROPOFF
# ==========================================
# Carries the katydid to its dropoff spot, releases it, and backs away.
# (Motors and drive base are set up in A_Main_Program.py and passed into run())
#
# NOTE: Every number marked TUNE is a starting guess and has to be
# measured and tested on the mat.
# ==========================================

from pybricks.tools import wait, StopWatch
from pybricks.parameters import Stop

def run(robot, right_motor, left_motor):
    robot.settings(straight_speed=1000, straight_acceleration=200, turn_rate=100, turn_acceleration=100)

    # 1. Drive to the katydid dropoff area
    robot.straight(750)                      # TUNE: distance to the dropoff spot
    robot.turn(-47)                          # TUNE: angle to face the dropoff
    robot.straight(125)
    robot.straight(-125)
    robot.turn(47)
    robot.straight(-750)

    # 2. Lower the arm / release the katydid
    # left_motor.run_angle(800, -180)        # TUNE: angle to release the katydid
    # robot.straight(100)                    # TUNE: push it into place
    # left_motor.run_angle(800, 180)         # TUNE: raise the arm back up

    # 3. Back away so the robot isn't touching it, then head home
    # robot.straight(-100)                   # TUNE: back off
    # robot.turn(-45)                        # TUNE: face home
    # robot.settings(straight_speed=800)
    # robot.straight(-600)                   # TUNE: drive back to base

    # ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
    # Date    Robot  Change              Results               Score
    # -------------------------------------------------------------------
