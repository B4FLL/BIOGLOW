# ==========================================
# RUN 1: DRONE SURVEY + EXPLODING SEEDS
# ==========================================
# This run scores 2 missions in one route:
#   - Drone Survey    (Mission 01) : Drone no longer touching the mat        = 20 pts
#       Bonus: LiDAR map completely flipped over AND scan marker
#              at least partly in the survey area                         = +10 pts
#   - Exploding Seeds (Mission 02) : Each seed no longer touching the stalk  = 10 pts each
#                                              TOTAL = 30 pts + 10 per seed!
#
# ROBOT INFO
# (Motors and drive base are set up in A_Main_Program.py and passed into run())
#
# Left wheel motor          : Port A (COUNTERCLOCKWISE)
# Right wheel motor         : Port E (CLOCKWISE)
# Front attachment motor    : Port B - used in this run
# Back attachment motor     : Port F - not used in this run
# Color sensor (top)        : Port C - picks this run from the color of a LEGO brick (Black = Run 1)
# Color sensor (bottom)     : Port D - line following (not implemented yet)
#
# Wheel diameter  : 62.4 mm
# Axle track      : 108.204 mm
# Gyro            : OFF for this run, turned back ON at the end
#
# FRONT ARM GEAR SETUP: 12t → 20t → 12t → 20t (two reduction stages!)
# Each stage: 20 ÷ 12 = 1.67
# Total ratio: 1.67 × 1.67 = 2.78:1
# Formula: motor degrees ÷ 2.78 = arm degrees
# Example: 350° on motor ÷ 2.78 = ~126° of actual arm movement
# The arm turns slower than the motor but with 2.78x more force - great for lifting!
#
# NOTE: The movements below are still last season's route and need to be
# re-tuned for the Drone Survey and Exploding Seeds models.
# ==========================================

from pybricks.tools import wait, hub_menu, StopWatch
from pybricks.parameters import Stop

def run(robot, front_attachment, back_attachment):
    # Create the stopwatch
    timer = StopWatch()

    # Start/reset it
    timer.reset()

    #Turn off gyro for this route
    robot.use_gyro(False)

    # Set current arm position as zero / home before starting
    # This makes sure all the angles below are measured from the same spot every time
    front_attachment.reset_angle(0)

    # ---- DRIVE OUT TO THE MISSIONS ----
    # Drive forward 500mm out from home base
    robot.settings(straight_speed=500)
    robot.straight(500)

    # Drop the front arm down
    # run_angle(speed, degrees)
    #   speed  : how fast the motor spins (max 1000)
    #   degrees: how far the motor rotates
    # 350° motor ÷ 2.78 = ~126° of actual arm movement
    front_attachment.run_angle(850, -350)   # speed=850 (fast), degrees=-350 (drop down)

    # Small turn right to fine tune alignment
    robot.turn(5)

    # Drop down ~11 more degrees to fully hook in
    # 30 motor degrees ÷ 2.78 = ~11 degrees of actual arm movement
    front_attachment.run_angle(200, -30)   # slow speed for precision
    wait(200)                              # let the arm fully settle before moving

    # Nudge back slightly to get into position
    robot.settings(straight_speed=475)
    robot.straight(-40)

    # Drive back slowly while the arm is hooked in
    robot.settings(straight_speed=225)
    robot.straight(-150)

    # Nudge forward slightly to unhook
    robot.settings(straight_speed=475)
    robot.straight(50)

    # Raise the arm back up #this clicks a bit
    # 500° motor ÷ 2.78 = ~180° of actual arm movement
    front_attachment.run_angle(450, 500) #change from 500 for first number

    # Drive back to reposition
    robot.settings(straight_speed=500)
    robot.straight(-105)

    # Turn left to line up the arm
    robot.turn(-15)

    # Drop the arm down
    # 650° motor ÷ 2.78 = ~234° of actual arm movement
    front_attachment.run_angle(1000, -650)

    # Swing the arm back
    # 450° motor ÷ 2.78 = ~162° of actual arm movement
    front_attachment.run_angle(-1000, -450)

    # ---- RETURN HOME ----
    # Turn left to aim back toward home base
    robot.turn(-25) #-40

    # Drive back to home base at full speed
    robot.settings(straight_speed=750)
    robot.straight(-640, Stop.COAST)

    #Turn Gyro Back On for Next Route
    robot.use_gyro(True)

    # Check how much time has passed (in milliseconds)
    #print(timer.time())  # prints milliseconds e.g. 1500 = 1.5 seconds
