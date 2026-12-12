n=98765
suma_cyfr=0
while(n>0):
    suma_cyfr+=n%10
    n//=10
    
assert suma_cyfr == 35
print("✅ Wszystkie testy zaliczone!")