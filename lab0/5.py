liczby = [1, 3, 4, 6, 8, 9, 12, 15, 17]
wynik = [x**3 for x in liczby if x % 3 == 0]
print(wynik)

slowa = ["kot", "Pies", "słoń", "Mysz", "lew"]
duze = [s.upper() for s in slowa if s[0].isupper()]
print(duze)

assert wynik == [27, 216, 729, 1728, 3375]
assert duze == ["PIES", "MYSZ"]
print("✅ Wszystkie testy zaliczone!")