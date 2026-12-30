# main.py

from core.pixel.screen import Screen
from core.rendering.engine import Engine
from core.rendering.ui_widget import UIWidget
import core.utils.io_utils as io_utils
from data.default import COLORS, DIMS, PERFORMANCE_LEVELS, SLOPE, DIRECTION
print("S")

LOG_PATH="..\\log\\"
NUMERICAL_FORM_PATH=LOG_PATH+"matrix.txt"

io_utils.dir_create(LOG_PATH)

SCREEN_DIM=DIMS["320x320"]  
WIDTH=SCREEN_DIM[0]
HEIGHT=SCREEN_DIM[1]

ui=UIWidget(WIDTH,HEIGHT)

def main():
    screen=Screen(WIDTH,HEIGHT)
    engine=Engine(PERFORMANCE_LEVELS["level2"])
    engine.slope2color(screen,COLORS["red"],COLORS["ltblue"],SLOPE["max"],DIRECTION["vertical"])
    screen.save(NUMERICAL_FORM_PATH)
    ui.setup(screen)
    ui.run_normally()

main()