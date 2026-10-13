import matplotlib.pyplot as plt
import numpy as np
from matplotlib.widgets import Slider

WALL_HEIGHT = 15.0

np.random.seed(42)
holds = np.sort(np.random.uniform(0.5, 14.8, 30))


def calculate_path(height):

    reach = height * 1.2 
    pos = 0
    path = [0]
    while pos < WALL_HEIGHT:

        reachable = [h for h in holds if h > pos and (h - pos) <= reach]
        pos = max(reachable) if reachable else pos + reach
        path.append(pos)
    return path


fig, ax = plt.subplots(figsize=(6, 9))
plt.subplots_adjust(bottom=0.2)
ax.set_facecolor('#f0f0f0') 


initial_h = 1.75
path_line, = ax.plot([0]*len(calculate_path(initial_h)), calculate_path(initial_h), 
                    'ro-', linewidth=3, markersize=10, label="Climber Path")
ax.scatter([0]*len(holds), holds, color='black', s=40, label="Wall Holds")

ax.set_title(f"Speed Climbing: Reach Glitch Simulation")
ax.set_ylim(-0.5, 16)
ax.set_ylabel("Wall Height (Meters)")
ax.set_xticks([])

ax_slider = plt.axes([0.2, 0.05, 0.6, 0.03])
h_slider = Slider(ax_slider, 'Height (m)', 1.5, 2.1, valinit=initial_h, color='#2c3e50')

def update(val):
    new_h = h_slider.val
    new_path = calculate_path(new_h)
    path_line.set_ydata(new_path)
    path_line.set_xdata([0]*len(new_path))
    ax.set_title(f"Height: {new_h:.2f}m | Moves: {len(new_path)-1}")
    fig.canvas.draw_idle()

h_slider.on_changed(update)
plt.legend(loc='upper right')
plt.show()
