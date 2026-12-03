# ==========================================
# RUN 7: ANT AND SHARK
# ==========================================
# This run does the Ant and Shark missions.
#
# ROBOT INFO
# (Motors and drive base are set up in A_Main_Program.py and passed into run())
#
# MOTOR NOTE: the old "P7_ Ant_Shark.py" had the two attachment motors
# swapped (its "right_motor" was Port F). Names here match A_Main_Program.py:
#   old right_motor (Port F) -> left_motor here
#
# NOTE: Every line marked TUNE is a placeholder. Enter values that you
# have measured and tested on the mat.
# ==========================================

from pybricks.tools import wait, StopWatch
from pybricks.parameters import Stop

def run(robot, right_motor, left_motor):
    # 1. Ant
    robot.straight(575)
    robot.turn(-45)
    robot.straight(195)
    robot.turn(37)
    robot.straight(30)
    left_motor.run_angle(300, -120)
    robot.straight(-140)
    robot.straight(40)
    left_motor.run_angle(300, 120)

    # 2. Shark
    # robot.turn(0)                  # TUNE: angle to face the Shark
    # robot.straight(300)            # TUNE: distance to the Shark
    # right_motor.run_angle(300, 90)    # TUNE: motor, speed and angle

    # 3. Return to base
    # robot.turn(0)                  # TUNE: face home
    # robot.straight(-800)           # TUNE: drive back to base

    # ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
    # Date    Robot  Change              Results                   Score
    #
    # -------------------------------------------------------------------
