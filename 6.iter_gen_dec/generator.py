# creating a generator function to yield numbers from 1 to n
def number_generator(n):
    for i in range(1, n + 1):
        yield i

# using the generator to calculate the sum of numbers from 1 to 100
gen = number_generator(100)

total = sum(gen)

print("The sum of numbers from 1 to 100 is:", total)