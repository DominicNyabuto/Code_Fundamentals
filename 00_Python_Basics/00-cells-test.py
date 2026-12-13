# %% Cell 1
import numpy as np
import matplotlib.pyplot as plt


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
import pandas as pd
df = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
df

# %% Cell 2: Plot data
import matplotlib.pyplot as plt
df.plot(kind="bar")
plt.show()
