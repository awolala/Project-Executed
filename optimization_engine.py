import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import linprog

# Project: Industrial Resource Optimization Engine (Enhanced Version)
# Industrial Resource Optimization Engine

## Overview
#This project demonstrates the application of mathematical optimization and decision intelligence in solving real-world industrial resource allocation problems.

#The model determines the optimal number of products to produce in order to maximize profit under limited machine and labor constraints.


def optimize_resources():
    # Objective function (maximize profit)
    c = [-50, -80]

    # Constraints
    A = [[1, 2], [3, 1]]
    b = [100, 90]

    bounds = [(0, None), (0, None)]

    result = linprog(c, A_ub=A, b_ub=b, bounds=bounds, method='highs')

    if result.success:
        x, y = result.x
        max_profit = -result.fun

        print("\n--- Optimization Successful ---")
        print(f"Product A: {x:.2f}")
        print(f"Product B: {y:.2f}")
        print(f"Max Profit: ${max_profit:.2f}")

        # ✅ Save results
        df = pd.DataFrame({
            'Product A': [x],
            'Product B': [y],
            'Max Profit': [max_profit]
        })
        df.to_csv("optimization_results.csv", index=False)

        # ✅ Visualization
        plot_feasible_region(x, y)

    else:
        print("Optimization failed:", result.message)


def plot_feasible_region(opt_x, opt_y):
    x = np.linspace(0, 100, 400)

    # Constraints lines
    y1 = (100 - x) / 2      # Machine constraint
    y2 = 90 - 3 * x         # Labor constraint

    y1 = np.maximum(0, y1)
    y2 = np.maximum(0, y2)

    plt.figure()
    plt.plot(x, y1, label="Machine Constraint")
    plt.plot(x, y2, label="Labor Constraint")

    plt.fill_between(x, 0, np.minimum(y1, y2), alpha=0.3)

    # Optimal point
    plt.scatter(opt_x, opt_y)
    plt.text(opt_x, opt_y, " Optimal Solution")

    plt.xlabel("Product A")
    plt.ylabel("Product B")
    plt.title("Feasible Region & Optimal Solution")
    plt.legend()

    plt.savefig("optimization_plot.png")
    plt.show()


if __name__ == "__main__":
    optimize_resources()