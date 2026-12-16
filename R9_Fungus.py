# ==========================================
# RUN 9: FUNGUS
# ==========================================
#
# ROBOT INFO
# (Motors and drive base are set up in A_Main_Program.py and passed into run())
#
# MOTOR NOTE: P9_Fungus.py has the two attachment motors swapped
# (its "right_motor" is Port F). Names here match A_Main_Program.py:
#   P9 right_motor (Port F) -> left_motor here
#
# NOTE: Every line marked TUNE is a placeholder. Enter values that you
# have measured and tested on the mat.
# ==========================================

from pybricks.tools import wait, StopWatch
from pybricks.parameters import Stop

def run(robot, right_motor, left_motor):
    # 1. Fungus
    robot.straight(575)
    robot.turn(-45)
    robot.straight(195)
    robot.turn(37)
    robot.straight(30)
    left_motor.run_angle(300, -160)
    robot.straight(100)
    robot.straight(-120)
    left_motor.run_angle(300, 120)
    robot.straight(-100)

    # 2. Next mission
    # robot.turn(0)                  # TUNE: angle to face the next mission
    # robot.straight(300)            # TUNE: distance
    # right_motor.run_angle(300, 90)    # TUNE: motor, speed and angle

    # 3. Return to base
    # robot.turn(0)                  # TUNE: face home
    # robot.straight(-800)           # TUNE: drive back to base

    # ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
    # Date    Robot  Change              Results                   Score
    #
    # -------------------------------------------------------------------
