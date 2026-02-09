import numpy as np
import matplotlib.pyplot as plt

v = np.logspace(0, 40, 41)
y = np.sin(v * np.pi)
plt.loglog(v, np.abs(y)) # Double log plot, values on y-axis must be positive.
plt.show()