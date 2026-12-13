from ucimlrepo import fetch_ucirepo
heart = fetch_ucirepo(id=45)
X = heart.data.features
y = heart.data.targets

print("Shape of X:", X.shape)

print("\nFirst 5 rows:")
print(X.head())

print("\nTarget values:")
print(y.value_counts())

print("\nMissing values per column:")
print(X.isnull().sum())

y = (y.iloc[:, 0] > 0).astype(int)
data = X.copy()
data["target"] = y
data = data.dropna()

X = data.drop("target", axis=1)
y = data["target"]

print("\nAfter cleaning:")
print("Shape of X:", X.shape)
print("Disease vs no disease:")
print(y.value_counts())
print("Missing values left:", X.isnull().sum().sum())