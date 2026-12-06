import random
import matplotlib.pyplot as plt
import numpy as np

SQUARE = [(0,0), (0, 1), (1, 1), (1, 0)]
K4 = [(0, 0), (1, 0),(0.5, 0.5), (0.5, 1)]
PATH1 = [0, 1, 7, 2, 6, 3, 5, 4]
PATH2 = [1, 2, 0, 3, 7, 4, 6, 5]
PATH3 = [2, 3, 1, 4, 0, 5, 7, 6]
PATH4 = [3, 4, 2, 5, 1, 6, 0, 7]


def get_line_eq(p1: tuple, p2:tuple):
    rise = p2[1] - p1[1]
    run = p2[0] - p1[0]
    try:
        slope = rise / run
        intercept = p1[1] - slope * p1[0]
    except ZeroDivisionError:
        slope = np.inf
        intercept = np.nan
    return slope, intercept


def generate_points(n):
    # Choose max_int to give lots of space for the number of random points
    max_int = n ** 2
    # Start with some random point...
    points = [(random.randint(-max_int, max_int), random.randint(-max_int, max_int))]
    lines_added = []
    while len(points) < n:
        # While we do not have enough points, choose some random test point to add
        x, y = random.randint(-max_int, max_int), random.randint(-max_int, max_int)
        if (x, y) not in points:
            # Check against every point in our current set to make sure no duplicate lines are created
            temp = []
            check = True
            for p in points:
                slope, intercept = get_line_eq((x,y), p)
                # If two points create the same slope, intercept as some other added points, they all must be collinear
                if (slope, intercept) in lines_added:
                    check = False
                    break
                else:
                    temp.append((slope, intercept))
            if check:
                points.append((x, y))
                lines_added.extend(temp)
    return points, lines_added


def generate_random_graph(ax: plt.Axes, n: int):
    points, lines = generate_points(n)
    cmp = plt.get_cmap('hsv')
    color = 0
    color_step = 1/n
    while points:
        p1 = points.pop()
        for p2 in points:
            ax.plot([p1[0], p2[0]],[p1[1], p2[1]], color=cmp(color), marker="o")
        color += color_step
    return ax


def generate_regular_ngon(ax, n: int):
    degrees = np.linspace(0, 2*np.pi, n, endpoint=False)
    x = np.cos(degrees)
    y = np.sin(degrees)
    points = np.column_stack((x , y))
    cmp = plt.get_cmap('hsv')
    color = 0
    color_step = 1 / n
    for i in range(points.shape[0]):
        p1 = points[0, :]
        points = points[1:, :]
        for p2 in points:
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=cmp(color), marker="o")
        color += color_step
        last_point = p1
    ax.plot(last_point[0], last_point[1], color="black", marker="o")
    return ax


def plot_points(ax: plt.Axes, points: list):
    while points:
        p1 = points.pop()
        for p2 in points:
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color="black", marker="o")
    return ax


def plot_square(ax: plt.Axes):
    points = SQUARE.copy()
    while points:
        p1 = points.pop()
        for p2 in points:
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color="black", marker="o")
    ax.plot([SQUARE[0], SQUARE[2]], color="red")


def plot_ngon_paths(ax: plt.Axes, disturbance: bool = False):
    degrees = np.linspace(0, 2 * np.pi, 8, endpoint=False)
    disturb = [random.randint(1, 10) for x in range(8)]
    x = np.cos(degrees) * (disturb if disturbance else 1)
    y = np.sin(degrees) * (disturb if disturbance else 1)
    points = np.column_stack((x, y))
    cmp = plt.get_cmap('hsv')
    color = 0
    color_step = 1 / 4
    for path in [PATH1, PATH2, PATH3, PATH4]:
        for j in range(len(path) - 1):
            p1 = points[path[j],:]
            p2 = points[path[j + 1], :]
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=cmp(color), marker="o")
        color += color_step
    return ax


def main():
    # n=4 Case for min 2 colors and Case for min 1 color
    fig, ax = plt.subplots(1, 2, figsize=(8,8))
    fig.set_size_inches(8, 4)
    fig.suptitle("N = 4 All Cases")
    ax[0].set_title("Outside")
    ax[1].set_title("Inside")
    plot_square(ax[0])
    plot_points(ax[1], K4)
    # Showing n-gons
    fig1, ax1 = plt.subplots(1, 2, figsize=(8,8))
    fig1.set_size_inches(8, 4)
    fig1.suptitle("Regular Even N-gons")
    ax1[0].set_title("Valid Coloring Hexagon")
    ax1[1].set_title("Valid Coloring Octagon")
    generate_regular_ngon(ax1[0], 6)
    generate_regular_ngon(ax1[1], 8)
    # Random Point Sets
    fig2, ax2 = plt.subplots(1, 2, figsize=(8,8))
    fig2.set_size_inches(8, 4)
    fig2.suptitle("Random Point Sets")
    ax2[0].set_title("6 Random Points")
    ax2[1].set_title("10 Random Points")
    generate_random_graph(ax2[0], 6)
    generate_random_graph(ax2[1], 10)
    # Showing the Path method example
    fig3, ax3 = plt.subplots(1, 2, figsize=(8, 8))
    fig3.set_size_inches(8, 4)
    fig3.suptitle("n = 8 Colored by Path")
    plot_ngon_paths(ax3[0])
    plot_ngon_paths(ax3[1], True)
    plt.show()


if __name__ == "__main__":
    main()