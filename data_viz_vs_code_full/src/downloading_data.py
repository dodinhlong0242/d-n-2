from .utils.data_tools import fetch_weather_csv, fetch_earthquakes
from .utils.plot_tools import (
    plot_weather_matplotlib,
    plot_earthquakes_map_plotly,
)


def run_demo():
    print("Chạy demo Chương 16 - Downloading Data...")
    dates, highs = fetch_weather_csv()
    plot_weather_matplotlib(dates, highs)

    mags, lons, lats, titles = fetch_earthquakes()
    plot_earthquakes_map_plotly(mags, lons, lats, titles)
