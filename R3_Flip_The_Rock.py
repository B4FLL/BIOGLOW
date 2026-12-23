# ==========================================
# RUN 3: FLIP THE ROCK
# ==========================================
# Mission 03 - Flip the Rock
# Later this run will also do Lucky Leaves (4) and Reaching Roots (5).
#
# ROBOT INFO
# (Motors and drive base are set up in A_Main_Program.py and passed into run())
#
# NOTE: Every number marked TUNE is a starting guess and has to be
# measured and tested on the mat.
# ==========================================

from pybricks.tools import wait, StopWatch
from pybricks.parameters import Stop

def run(robot, right_motor, left_motor):
    # ---- START ----
    # Starting position: TUNE (write the mat position and heading here)

    # 1. Drive to the rock
    robot.settings(straight_speed=1000, straight_acceleration=1000, turn_rate=1000, turn_acceleration=1000)
    robot.straight(500)          # TUNE: distance to the rock
    robot.turn(0)                # TUNE: angle to face the rock

    # 2. Go back to base
                                 # TUNE: how far the arm goes down
    robot.straight(-500)         # TUNE: slide the arm under the rock

    # ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
    # Date    Robot  Change              Results               Score
    # Nov 28  4001   Baseline            1 1 1 1 1 1 1   7/7   (100%)
    # -------------------------------------------------------------------
