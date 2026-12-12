fizzbuzz = []
for i in range(1, 16):
    if i % 3 == 0 and i % 5 == 0:
        fizzbuzz.append("FizzBuzz")
    elif i % 3 == 0:
        fizzbuzz.append("Fizz")
    elif i % 5 == 0:
        fizzbuzz.append("Buzz")
    else:
        fizzbuzz.append(i)
print(fizzbuzz)


assert fizzbuzz == [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz"]
print("✅ Wszystkie testy zaliczone!")
     