zdanie = "  Python to świetny język  "
czyste = zdanie.strip()
wielkie = czyste.upper()
slowa = czyste.split()
liczba_slow = len(slowa)
odwrocone = czyste[::-1]
powitanie = (f"Zdanie ma {liczba_slow} słowa i {len(czyste)} znaki")


assert czyste == "Python to świetny język"
assert wielkie == "PYTHON TO ŚWIETNY JĘZYK"
assert slowa == ["Python", "to", "świetny", "język"]
assert liczba_slow == 4
assert odwrocone == "kyzęj ynteiwś ot nohtyP"
assert powitanie == "Zdanie ma 4 słowa i 23 znaki"
print("✅ Wszystkie testy zaliczone!")
