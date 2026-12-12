liczby = [1, 3, 4, 6, 8, 9, 12, 15, 17]
slowa = ["kot", "Pies", "słoń", "Mysz", "lew"]
wynik=[x**3 for x in liczby if x%3==0]
duze=[slowo.upper() for slowo in slowa if slowo[0].isupper()]

assert wynik == [27, 216, 729, 1728, 3375]
assert duze == ["PIES", "MYSZ"]
print("✅ Wszystkie testy zaliczone!")