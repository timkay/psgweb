print('hello, world')

import matplotlib
print(matplotlib.figure)
import numpy as np

# mpl.use("module://matplotlib.backends.html5_canvas_backend")

fig = matplotlib.figure.Figure(figsize=(5, 4), dpi=100)
t = np.arange(0, 3, .01)
fig.add_subplot(111).plot(t, 2 * np.sin(2 * np.pi * t))

fig.show()