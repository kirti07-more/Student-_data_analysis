import pandas as pd

data = {
    "Name": ["A", "B", "C", "D"],
    "Marks": [80, 70, 90, 60]
}

df = pd.DataFrame(data)

print("Average Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())