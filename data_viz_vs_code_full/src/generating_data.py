from .utils.data_tools import random_walk, roll_two_dice
from .utils.plot_tools import (
    plot_random_walk_matplotlib,
    plot_dice_hist_matplotlib,
    plot_random_walk_plotly,
)


def run_demo():
    print("Chạy demo Chương 15 - Generating Data...")
    x_values, y_values = random_walk()
    plot_random_walk_matplotlib(x_values, y_values)

    counter = roll_two_dice()
    plot_dice_hist_matplotlib(counter)

    plot_random_walk_plotly(x_values, y_values)
