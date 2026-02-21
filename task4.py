from collections import Counter

data = Counter(input("Введите строку: ").lower().split())
for w, cnt in data.items():
	print(f"{w}: {cnt}")

