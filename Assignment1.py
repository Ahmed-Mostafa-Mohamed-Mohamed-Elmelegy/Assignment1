
products = ["  LAPTOP ", "phone  ", "  Tablet", "CAMERA  "]

cleaned_products = list(map(lambda p: p.strip().title(), products))
print(cleaned_products)



['Laptop', 'Phone', 'Tablet', 'Camera']



celsius = [0, 10, 20, 30, 40]

fahrenheit = list(map(lambda c: (9/5)*c + 32, celsius))
print(fahrenheit)

products = ["  LAPTOP ", "phone  ", "  Tablet", "CAMERA  "]
cleaned_products = list(map(lambda p: p.strip().title(), products))
print(cleaned_products)

celsius = [0, 10, 20, 30, 40]
fahrenheit = list(map(lambda c: (9/5)*c + 32, celsius))
print(fahrenheit)

nums = [1, 2, 3, 4, 5]
result = list(map(lambda x: x**2 + 10, nums))
print(result)

words = ["python", "lambda", "programming", "map", "function"]
chars = list(map(lambda w: (w[0], w[-1]), words))
print(chars)

marks = [[45, 80, 70], [90, 60, 100], [88, 76, 92]]
increased = list(map(lambda row: list(map(lambda x: round(x * 1.05), row)), marks))
print(increased)

numbers = [5, 10, 15, 20, 25]
mn, mx = min(numbers), max(numbers)
normalized = list(map(lambda x: (x - mn) / (mx - mn), numbers))
print(normalized)

sentences = ["I love python", "lambda functions are powerful", "map is useful"]
word_lengths = list(map(lambda s: list(map(len, s.split())), sentences))
print(word_lengths)