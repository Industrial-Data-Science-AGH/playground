oceny = [5, 3, 4, 5, 2, 4, 5, 3]
unikalne=list(set(sorted(oceny)))
liczba_piatek=oceny.count(5)
srednia=sum(oceny)/len(oceny)
srednia=round(srednia,2)
student={"imie":"Ola","oceny":oceny}
student["zaliczone"]= srednia>=3.0
assert unikalne == [2, 3, 4, 5]
assert liczba_piatek == 3
assert srednia == 3.88
assert student["imie"] == "Ola" and student["oceny"] == oceny
assert student["zaliczone"] is True
print("✅ Wszystkie testy zaliczone!")