from .utils.data_tools import fetch_top_python_repos, fetch_hn_top_stories
from .utils.plot_tools import plot_github_repos_bar


def run_demo():
    print("Chạy demo Chương 17 - Working with APIs...")

    repos = fetch_top_python_repos()
    names = [repo["name"] for repo in repos]
    stars = [repo["stargazers_count"] for repo in repos]
    plot_github_repos_bar(names, stars)

    stories = fetch_hn_top_stories()
    print("Top stories trên Hacker News:")
    for s in stories:
        print(f"- ({s['score']} điểm) {s['title']}")
