# ==========================================
# RUN 1: DRONE SURVEY
# ==========================================
#   - Drone Survey    (Mission 01) : Drone no longer touching the mat        = 20 pts
#       Bonus: LiDAR map completely flipped over AND scan marker
#              at least partly in the survey area                         = +10 pts
#
# Exploding Seeds (Mission 02) is its own run: R2_Exploding_Seeds.py
#
# ROBOT INFO
# (Motors and drive base are set up in A_Main_Program.py and passed into run())
#
# Right motor               : Port B
# Left motor                : Port F
# Gyro                      : ON (set by reset_robot() in A_Main_Program.py)
#
# NOTE: Route copied from P1_Drone_Survey.py. It was tuned with axle_track
# 95.1, but the main program uses 108.204, so turns may need re-tuning.
# ==========================================

from pybricks.tools import wait, StopWatch
from pybricks.parameters import Stop

def run(robot, right_motor, left_motor):
    # Starting position (211, 53), east (89.3 degrees)
    # Drive straight to the first mission (Drone Survey)
    robot.settings(straight_speed=1000, straight_acceleration=1000, turn_rate=1000, turn_acceleration=1000)
    robot.straight(775) #875
    robot.turn(-26.2)
    robot.straight(30)
    robot.turn(5)
    robot.straight(85)
    robot.turn(-75)
    robot.turn(75)
    robot.straight(-780)

    # ---------------- TEST LOG (1 = worked, 0 = failed) ----------------
    # Date    Robot  Change              Results                   Score
    # Nov 18  4001   Baseline            1 1 0 1 0 0 0 0 0 1 1 0    5/12  (42%)
    # Nov 18  4003   Baseline            1 1 0 0 0 0 0 0 1 1 1 0    5/12  (42%)
    # Nov 27  4001   T1: Adjusted turn   1 1 1 1 1 0 1 1 1 1 0 1   10/12  (83%)
    # Nov 27  4001   T2: Attachment fix
    # Dec 2   4001   Change to the code  1                            -/12
    # -------------------------------------------------------------------
