import numpy as np
import matplotlib.pyplot as plt

# Grid size
width, height = 800, 800
xmin, xmax, ymin, ymax = -2, 1, -1.5, 1.5

# Complex plane
x = np.linspace(xmin, xmax, width)
y = np.linspace(ymin, ymax, height)
X, Y = np.meshgrid(x, y)
C = X + 1j * Y
Z = np.zeros_like(C)
M = np.full(C.shape, True, dtype=bool)

for i in range(100):
    Z[M] = Z[M] * Z[M] + C[M]
    M[np.abs(Z) > 2] = False

plt.imshow(M, cmap="inferno", extent=[xmin, xmax, ymin, ymax])
plt.axis("off")
plt.show()

