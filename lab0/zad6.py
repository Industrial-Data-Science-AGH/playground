fizzbuzz=[]
for i in range(1,16):
    temp=""
    if i%3==0:
        temp+="Fizz"
    if i%5==0:
        temp+="Buzz"
    if len(temp)>0:
        fizzbuzz.append(temp)
    else:
        fizzbuzz.append(i)
assert fizzbuzz == [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz"]
print("✅ Wszystkie testy zaliczone!")