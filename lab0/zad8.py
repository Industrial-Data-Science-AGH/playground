def statystyki(*liczby):
    if len(liczby)==0:
        return None
    else:
        return {"min":min(liczby),"max":max(liczby),"srednia":sum(liczby)/len(liczby)}
def wizytowka(imie, **dane):
    if(dane=={}):
        return imie
    lista=[]
    for klucz in dane:
        lista.append(str(klucz)+": "+str(dane[klucz]))
    wynik=", ".join(lista)
    return " | ".join([imie, wynik])
def main():
    assert statystyki(4, 8, 6) == {"min": 4, "max": 8, "srednia": 6}
    assert statystyki(5) == {"min": 5, "max": 5, "srednia": 5}
    assert statystyki() is None
    assert wizytowka("Ola", miasto="Kraków", wiek=21) == "Ola | miasto: Kraków, wiek: 21"
    assert wizytowka("Kuba") == "Kuba"
    print("✅ Wszystkie testy zaliczone!")
main()