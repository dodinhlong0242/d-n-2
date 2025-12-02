import matplotlib.pyplot as plt
from plotly.offline import plot
from plotly import graph_objs as go
import plotly.express as px


def plot_random_walk_matplotlib(x_values, y_values):
    plt.style.use("seaborn-v0_8")
    fig, ax = plt.subplots(figsize=(10, 6))
    point_numbers = range(len(x_values))
    ax.scatter(x_values, y_values, c=point_numbers, cmap=plt.cm.Blues, s=5)
    ax.set_title("Random Walk - Matplotlib")
    plt.show()


def plot_dice_hist_matplotlib(counter):
    values = sorted(counter.keys())
    frequencies = [counter[v] for v in values]

    plt.style.use("seaborn-v0_8")
    fig, ax = plt.subplots()
    ax.bar(values, frequencies)
    ax.set_title("Histogram tung 2 viên xúc xắc (Matplotlib)")
    ax.set_xlabel("Tổng mặt xúc xắc")
    ax.set_ylabel("Số lần xuất hiện")
    plt.show()


def plot_random_walk_plotly(x_values, y_values, filename="random_walk_plotly.html"):
    fig = go.Figure(
        data=go.Scatter(
            x=x_values,
            y=y_values,
            mode="markers+lines",
            marker=dict(
                size=3,
                color=list(range(len(x_values))),
                colorscale="Blues",
            ),
        )
    )
    fig.update_layout(title="Random Walk - Plotly", xaxis_title="X", yaxis_title="Y")
    plot(fig, filename=filename)
    print(f"Đã lưu {filename}")


def plot_weather_matplotlib(dates, highs):
    plt.style.use("seaborn-v0_8")
    fig, ax = plt.subplots()
    ax.plot(dates, highs, c="red")
    ax.set_title("Nhiệt độ cao hàng ngày - Sitka 2018", fontsize=16)
    ax.set_xlabel("", fontsize=12)
    fig.autofmt_xdate()
    ax.set_ylabel("Nhiệt độ (F)", fontsize=12)
    plt.show()


def plot_earthquakes_map_plotly(mags, lons, lats, titles, filename="earthquakes_map.html"):
    fig = px.scatter_geo(
        lon=lons,
        lat=lats,
        size=[max(m, 0) * 2 for m in mags],
        color=mags,
        color_continuous_scale="Viridis",
        title="Động đất >= 4.5 trong tuần (USGS)",
        hover_name=titles,
    )
    plot(fig, filename=filename)
    print(f"Đã lưu {filename}")


def plot_github_repos_bar(names, stars, filename="github_python_repos.html"):
    fig = go.Figure(data=[go.Bar(x=names, y=stars)])
    fig.update_layout(
        title="Top Python repos trên GitHub (theo số sao)",
        xaxis_title="Repository",
        yaxis_title="Stars",
    )
    plot(fig, filename=filename)
    print(f"Đã lưu {filename}")
