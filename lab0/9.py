from math import sqrt as pierwiastek, pi 
def oblicz_pole_kola(promien):
    if promien <= 0:
        return "Promień musi być większy od zera"
    return pi * promien ** 2

promienie = [1,2,3,4,5]
for promien in promienie:
    pole = oblicz_pole_kola(promien)
    print(round(pole, 2))

def promien_z_pola(pole):
    if pole <= 0:
        return "Pole musi być większe od zera"
    return pierwiastek(pole / pi)



assert abs(oblicz_pole_kola(1) - 3.14159) < 0.001
assert abs(oblicz_pole_kola(3) - 28.2743) < 0.001
assert oblicz_pole_kola(0) == "Promień musi być większy od zera"
assert oblicz_pole_kola(-2) == "Promień musi być większy od zera"
assert abs(promien_z_pola(oblicz_pole_kola(7)) - 7) < 0.0001
print("✅ Wszystkie testy zaliczone!")
     