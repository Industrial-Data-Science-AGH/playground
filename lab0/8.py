def statystyki(*liczby):
    if not liczby:
        return None
    return {
        "min": min(liczby),
        "max": max(liczby),
        "srednia": int(sum(liczby) / len(liczby))  
    }

def wizytowka(imie, **dane):
    if not dane:
        return imie
    szczegoly = ", ".join(f"{klucz}: {wartosc}" for klucz, wartosc in dane.items())
    return f"{imie} | {szczegoly}"


assert statystyki(4, 8, 6) == {"min": 4, "max": 8, "srednia": 6}
assert statystyki(5) == {"min": 5, "max": 5, "srednia": 5}
assert statystyki() is None
assert wizytowka("Ola", miasto="Kraków", wiek=21) == "Ola | miasto: Kraków, wiek: 21"
assert wizytowka("Kuba") == "Kuba"
print("✅ Wszystkie testy zaliczone!")