liczby = [1,2,3,4,5]
for i in liczby:
    print(i)

licznik = 1
while licznik <= 5:
    print(licznik)
    licznik += 1

suma_100 = 0
for x in range(1, 101):
    suma_100 += x
print(suma_100)


assert suma_100 == 5050
print("✅ Wszystkie testy zaliczone!")
     