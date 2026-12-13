import pandas as pd

g = pd.read_csv("glass.csv")

print("Dataset Shape:", g.shape)
print("\nColumns:")
print(g.columns)

t = g.iloc[:, -1]

c = sorted(t.unique())

print("\nClasses present in dataset:")
print(c)

print("\nNumber of classes:", len(c))

if len(c) == 2:
    print("\nComment:")
    print("\nThe dataset is a Binary Classification dataset.")
else:
    print("\nComment:")
    print("\nThe dataset is a Multi-Class Classification dataset.")
    print("Since there are more than two classes, it is a Multi-Class Classification dataset.")