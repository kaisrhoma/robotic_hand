# emg_plotter.py
import matplotlib.pyplot as plt
from collections import deque

class EMGPlotter:
    def __init__(self, window_size=100):
        plt.ion()
        self.fig, self.axs = plt.subplots(5, 1, figsize=(10, 8))
        self.buffers = [deque([0]*window_size, maxlen=window_size) for _ in range(5)]
        self.lines = []

        for i, ax in enumerate(self.axs):
            line, = ax.plot(self.buffers[i])
            self.lines.append(line)
            ax.set_ylim(0, 4096)
            ax.set_ylabel(f'Finger {i+1}')
            ax.grid(True)
        self.axs[-1].set_xlabel("Samples")

    def update(self, values):
        for i in range(5):
            self.buffers[i].append(values[i])
            self.lines[i].set_ydata(self.buffers[i])
        plt.pause(0.01)


if __name__ == "__main__":
    import random
    plotter = EMGPlotter()

    while True:
        values = [random.randint(0, 4096) for _ in range(5)]
        plotter.update(values)
