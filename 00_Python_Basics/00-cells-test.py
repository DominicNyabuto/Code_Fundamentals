# %% Cell 1
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# %% Cell 2
x = np.linspace(0, 2 * np.pi, 200)
y = np.sin(x)

# %% Cell 3
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(x, y, label="sin(x)")
ax.set_title("Zed REPL Inline Figure Test")
ax.legend()
plt.show()

# %% Cell 4: Load data
df = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
print(df)

# %% Cell 5: Plot data
df.plot(kind="bar")
plt.show()

