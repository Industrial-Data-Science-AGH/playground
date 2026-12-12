def bezpieczne_dzielenie(a,b):
    try:
        wynik=a/b
    except ZeroDivisionError:
        wynik=None
    return wynik
def na_liczby(teksty):
    lista=[]
    for i in teksty:
        try:
            temp=int(i)
        except ValueError:
            continue
        lista.append(temp)
    return lista
def main():
    assert bezpieczne_dzielenie(10, 4) == 2.5
assert bezpieczne_dzielenie(1, 0) is None
assert na_liczby(["1", "dwa", "3", "4.5", "-7"]) == [1, 3, -7]
assert na_liczby([]) == []
print("✅ Wszystkie testy zaliczone!")