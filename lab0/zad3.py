a,b=10,3
suma=a+b
roznica=a-b
iloczyn=a*b
iloraz=a/b
iloraz_calk=a//b
reszta=a%b
potega=a**b
if a%2==0:
    a_parzyste=True
else:
    a_parzyste=False
print(a_parzyste)

assert (a, b) == (10, 3)
assert (suma, roznica, iloczyn) == (13, 7, 30)
assert abs(iloraz - 3.3333) < 0.001
assert (iloraz_calk, reszta, potega) == (3, 1, 1000)
assert a_parzyste is True
print("✅ Wszystkie testy zaliczone!")
     