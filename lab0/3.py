a = 10
b = 3
suma = a + b
roznica = a - b
iloczyn = a * b
iloraz = a / b
iloraz_calk = a // b
reszta = a % b
potega = a ** b
print(f"{suma=}, {roznica=}, {iloczyn=}, {iloraz=}, {iloraz_calk=}, {reszta=}, {potega=}")
a_parzyste = bool(a % 2 == 0)


assert (a, b) == (10, 3)
assert (suma, roznica, iloczyn) == (13, 7, 30)
assert abs(iloraz - 3.3333) < 0.001
assert (iloraz_calk, reszta, potega) == (3, 1, 1000)
assert a_parzyste is True
print("✅ Wszystkie testy zaliczone!")