dziennik = {
    "Ola": [5, 4, 4, 4],
    "Kuba": [3, 2, 3, 2],
    "Ania": [5, 5, 4, 5],
    "Tomek": [2, 3, 2],
    "Zosia": [],
}

def srednia(oceny):
    if not oceny:
        return 0
    return round(sum(oceny) / len(oceny), 2)

def srednie(dziennik):
    return {imię: srednia(oceny) for imię, oceny in dziennik.items()}

def najlepszy(dziennik):
    srednie_oceny = srednie(dziennik)
    najlepsza_osoba = max(srednie_oceny, key=srednie_oceny.get)
    return najlepsza_osoba

def zagrozeni(dziennik, prog=3.0):
    return sorted([imię for imię, oceny in dziennik.items() if srednia(oceny) < prog])

def raport(dziennik):
    posortowani = sorted(
        dziennik.items(),
        key=lambda element: srednia(element[1]),
        reverse=True,
    )
    return "\n".join(
        f"{imię}: {srednia(oceny):.2f}" for imię, oceny in posortowani
    )

assert srednia([5, 4]) == 4.5
assert srednia([]) == 0
assert srednie(dziennik) == {"Ola": 4.25, "Kuba": 2.5, "Ania": 4.75, "Tomek": 2.33, "Zosia": 0}
assert najlepszy(dziennik) == "Ania"
assert zagrozeni(dziennik) == ["Kuba", "Tomek", "Zosia"]
assert zagrozeni(dziennik, prog=4.5) == ["Kuba", "Ola", "Tomek", "Zosia"]
assert raport(dziennik).splitlines() == ["Ania: 4.75", "Ola: 4.25", "Kuba: 2.50", "Tomek: 2.33", "Zosia: 0.00"]
print(raport(dziennik))
print("✅ Wszystkie testy zaliczone!")