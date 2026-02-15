my_tupple_1 = tuple(["1","2","3","4","5"])

my_tupple_2 = tuple(["Bmw", "Audi", "Porche", "Mercedes"])

numbers_cars = [my_tupple_1, my_tupple_2]

for row in numbers_cars:
    print(" | ".join(my_tupple_1))
    print("-" * 30)
    print(" | ".join(my_tupple_2))


