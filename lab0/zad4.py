for i in range(1,6):
    print(i)
i=1
while(i<=5):
    print(i)
    i+=1
suma_100=0
for i in range(1,101):
    suma_100+=i

assert suma_100 == 5050
print("✅ Wszystkie testy zaliczone!")