# ==========================================
# RUN 2: EXPLODING SEEDS
# ==========================================
#   - Exploding Seeds (Mission 02) : Each seed no longer touching the stalk  = 10 pts each
#
# ROBOT INFO
# (Motors and drive base are set up in A_Main_Program.py and passed into run())
#
# Right motor               : Port B - used in this run
# Left motor                : Port F - not used in this run
#
# NOTE: Route is still a first draft - needs to be tuned on the mat.
# ==========================================

from pybricks.tools import wait, StopWatch
from pybricks.parameters import Stop

def run(robot, right_motor, left_motor):
    timer = StopWatch()
    timer.reset()

    # ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
    # Date    Robot  Change              Results                   Score
    # -------------------------------------------------------------------
    robot.straight(450)
    right_motor.run_angle(500, 180, wait=False)  # start the arm, don't wait for it to finish
    robot.settings(straight_speed=800)            # fast (mm/s)
    robot.straight(-450)                          # drive back while the arm is turning
