dziennik = {
    "Ola": [5, 4, 4, 4],
    "Kuba": [3, 2, 3, 2],
    "Ania": [5, 5, 4, 5],
    "Tomek": [2, 3, 2],
    "Zosia": [],
}
def srednia(oceny):
    if len(oceny)==0:
        return 0
    return round(sum(oceny)/len(oceny),2)
def srednie(dziennik):
    wynik={}
    for klucz in dziennik:
        wynik[klucz]=srednia(dziennik[klucz])
    return wynik
def najlepszy(dziennik):
    maxsr=0
    maxx=""
    for klucz in dziennik:
        if srednia(dziennik[klucz])>maxsr:
            maxx=klucz
            maxsr=srednia(dziennik[klucz])
    return maxx
def zagrozeni(dziennik, prog=3.0):
    wynik=[]
    for klucz in dziennik:
        if srednia(dziennik[klucz])<prog:
            wynik.append(klucz)
    return sorted(wynik)
def raport(dziennik):
    wynik=""
    slownik=reversed(sorted(srednie(dziennik).items(), key=lambda klucz: klucz[1]))
    for klucz, wartosc in slownik:
        wynik+=f"{klucz}: {wartosc:.2f}\n"
    return wynik
def main():
   
    assert srednia([5, 4]) == 4.5
assert srednia([]) == 0
assert srednie(dziennik) == {"Ola": 4.25, "Kuba": 2.5, "Ania": 4.75, "Tomek": 2.33, "Zosia": 0}
assert najlepszy(dziennik) == "Ania"
assert zagrozeni(dziennik) == ["Kuba", "Tomek", "Zosia"]
assert zagrozeni(dziennik, prog=4.5) == ["Kuba", "Ola", "Tomek", "Zosia"]
assert raport(dziennik).splitlines() == ["Ania: 4.75", "Ola: 4.25", "Kuba: 2.50", "Tomek: 2.33", "Zosia: 0.00"]
print(raport(dziennik))
print("✅ Wszystkie testy zaliczone!")
main()
        