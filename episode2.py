# imports modules that are vidal for this project to work properly
import matplotlib.pyplot as plt
import plotly.express as px
import seaborn as sns
import numpy as np

# creates an array
days = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14])
watch_hours = np.array([4, 6, 12, 14, 19, 20, 18, 9, 24, 23, 26, 28, 29, 22])

# prints out the variables in a string form
print("Days: " + str(days))
print("Watch hours: ", str(watch_hours))
    

def generate_graph():
    # adjusts the size of the figure, you can adjust this to your liking
    plt.figure(figsize=(10, 6), dpi=120)
    #adjust to your liking
    plt.style.use('seaborn-v0_8-white') # A high DPI is recommended

    # creates the offset, you can adjust this to your liking
    plt.plot(days + 0.08, watch_hours - 0.4, color="#8ab8cf", alpha=0.1, linewidth=5)

    # adds gradient to the graph
    plt.fill_between(days, watch_hours, color="#bc2eff", alpha=0.2)

    # Creates an illusion of buttons
    plt.plot(days, watch_hours, color="#8cff98", linewidth=6, marker="o", markersize=9, markerfacecolor="skyblue", markeredgewidth=3)
    plt.grid(axis="y", linestyle="--", alpha=0.3)

    # make it yours!
    plt.title("Watch hours over a 14 day time period", fontsize=20, fontweight="bold", pad=10)
    plt.xlabel("Days", fontsize=15, color="#ff004c")
    plt.ylabel("Watch Hours Over 14 days", fontsize=15, color="#008cff")

    # Removes the spines, aka border lines
    sns.despine()

    # ensures that labels don't overlap on each other
    plt.tight_layout()

    # displays your graph
    plt.show()

    # if you are doing this in vs code locally and not on any online sandbox, uncomment this
    # to see your graph

    #plt.savefig("cool_graph.png")

# calls the function
generate_graph()
