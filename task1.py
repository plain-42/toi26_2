EMPTY_WORD = "<EMPTY_WORD>"
UNDEFINED  = "<UNDEFINED>"

def f(w: str, d: int) -> str:
	try:
		n = int(w)
		return str(n ** d)
	except:
		pass

	if d == 0:
		return EMPTY_WORD
	if d < 0:
		return UNDEFINED

	return w * d


words = input("Введите числа через пробел: ").split()
d = int(input("Введине степень: ")) 					# I don't check the input. If it is necessary, i can warp in
														# a try-except block and, just in case, print 'The input is incorrect'
print("Вывод:", end="")
for word in words:
	print(" " + f(word, d), end="")
print()