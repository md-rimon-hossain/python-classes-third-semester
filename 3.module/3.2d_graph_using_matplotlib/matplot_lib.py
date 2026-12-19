# Matplotlib : Simple 2D Line Graph
import matplotlib.pyplot as plt

# list of x and y values
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 25, 30]

# for plotting the graph
plt.plot(x, y)

# adding title and labels
plt.title("Simple 2D Line Graph")
plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")

# display the graph
plt.show()