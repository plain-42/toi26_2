keys   = set(input("Введите первый список: ").split())
values = set(input("Введите второй список: ").split())
print("Общие элементы:", *(keys & values))

