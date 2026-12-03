# ==========================================
# RUN 5: GRAND TREE
# ==========================================
# This run does the Grand Tree mission.
#
# ROBOT INFO
# (Motors and drive base are set up in A_Main_Program.py and passed into run())
#
# MOTOR NOTE: the old P5_Grand_Tree.py had the two attachment motors
# swapped (its "right_motor" was Port F). Names here match A_Main_Program.py:
#   old right_motor (Port F) -> left_motor here
#
# NOTE: Every line marked TUNE is a placeholder. Enter values that you
# have measured and tested on the mat.
# ==========================================

from pybricks.tools import wait, StopWatch
from pybricks.parameters import Stop

def run(robot, right_motor, left_motor):
    # 1. Drive to the Grand Tree
    robot.straight(725)            # TUNE: distance toward the Grand Tree
    robot.turn(-35)
    robot.settings(straight_speed=900, straight_acceleration=200, turn_rate=100, turn_acceleration=100)
    robot.straight(75)             # TUNE: final approach
    robot.settings(straight_speed=300, straight_acceleration=200, turn_rate=100, turn_acceleration=100)
    robot.straight(125)

    # 2. Do the mission with the attachment
    # left_motor.run_angle(300, 90)    # TUNE: motor, speed and angle

    # 3. Back away
    robot.straight(-225)           # TUNE: negative number backs up

    # 4. Return to base
    robot.turn(45)                 # TUNE: face home
    robot.straight(-650)           # TUNE: drive back to base

    # ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
    # Date    Robot  Change              Results                   Score
    #
    # -------------------------------------------------------------------
