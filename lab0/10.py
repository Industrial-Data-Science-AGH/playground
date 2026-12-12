def bezpieczne_dzielenie(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None
    
def na_liczby(teksty):
    wynik = []
    for tekst in teksty:
        try:
            wynik.append(int(tekst))
        except ValueError:
            continue
    return wynik


assert bezpieczne_dzielenie(10, 4) == 2.5
assert bezpieczne_dzielenie(1, 0) is None
assert na_liczby(["1", "dwa", "3", "4.5", "-7"]) == [1, 3, -7]
assert na_liczby([]) == []
print("✅ Wszystkie testy zaliczone!")
