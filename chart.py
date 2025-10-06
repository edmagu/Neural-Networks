import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 100, 500)
y = x  # both grow together

plt.figure(figsize=(7, 5))
plt.plot(x, y, linewidth=2, color='green')
plt.scatter([0, 100], [0, 100], s=60)
plt.xlim(0, 100)
plt.ylim(0, 100)
plt.xlabel("Language logit (0 → 100)")
plt.ylabel("Math logit (0 → 100)")
plt.title("Language and Math Logits Growing Together")
plt.grid(True)
plt.annotate("Both 100", xy=(100, 100), xytext=(70, 85),
             arrowprops=dict(arrowstyle="->", lw=1), ha="center")
plt.show()

