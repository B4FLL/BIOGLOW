# ==========================================
# RUN 7: DRIVE ACROSS THE BOARD
# ==========================================
# Drives the robot straight across the board. No missions or attachments.
# (Motors and drive base are set up in A_Main_Program.py and passed into run())
#
# NOTE: The distance is a starting guess and has to be
# measured and tested on the mat.
# ==========================================

from pybricks.tools import wait, StopWatch
from pybricks.parameters import Stop

def run(robot, right_motor, left_motor):
    # Drive across the board
    robot.settings(straight_speed=1000, straight_acceleration=200, turn_rate=100, turn_acceleration=100)
    robot.straight(2000)

    # ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
    # Date    Robot  Change              Results               Score
    # ------------------------------------------------------------ -------
