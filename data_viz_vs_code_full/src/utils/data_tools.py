import csv
import random
from datetime import datetime

import requests


def random_walk(n_points=5000):
    x_values = [0]
    y_values = [0]

    while len(x_values) < n_points:
        x_step = random.choice([1, -1])
        y_step = random.choice([1, -1])
        x_values.append(x_values[-1] + x_step)
        y_values.append(y_values[-1] + y_step)

    return x_values, y_values


def roll_two_dice(n_rolls=1000):
    from collections import Counter

    results = []
    for _ in range(n_rolls):
        result = random.randint(1, 6) + random.randint(1, 6)
        results.append(result)

    counter = Counter(results)
    return counter


def fetch_weather_csv():
    url = "https://raw.githubusercontent.com/ehmatthes/pcc_2e/master/chapter_16/the_csv_file/sitka_weather_2018_simple.csv"
    r = requests.get(url, timeout=20)
    r.raise_for_status()
    content = r.text.splitlines()
    reader = csv.reader(content)
    header_row = next(reader)

    dates, highs = [], []
    for row in reader:
        try:
            current_date = datetime.strptime(row[2], "%Y-%m-%d")
            high = int(row[5])
        except Exception:
            continue
        else:
            dates.append(current_date)
            highs.append(high)

    return dates, highs


def fetch_earthquakes():
    url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_week.geojson"
    r = requests.get(url, timeout=20)
    r.raise_for_status()
    data = r.json()

    mags, lons, lats, titles = [], [], [], []
    for feature in data["features"]:
        mag = feature["properties"]["mag"]
        lon, lat = feature["geometry"]["coordinates"][:2]
        title = feature["properties"]["title"]
        mags.append(mag)
        lons.append(lon)
        lats.append(lat)
        titles.append(title)

    return mags, lons, lats, titles


def fetch_top_python_repos():
    url = "https://api.github.com/search/repositories"
    params = {"q": "language:python", "sort": "stars", "per_page": 30}
    r = requests.get(url, params=params, timeout=20)
    r.raise_for_status()
    data = r.json()
    return data.get("items", [])


def fetch_hn_top_stories(limit=20):
    base = "https://hacker-news.firebaseio.com/v0"
    top_ids = requests.get(f"{base}/topstories.json", timeout=20).json()[:limit]
    stories = []
    for sid in top_ids:
        item = requests.get(f"{base}/item/{sid}.json", timeout=20).json()
        if item and "title" in item and "score" in item:
            stories.append(item)
    return stories
