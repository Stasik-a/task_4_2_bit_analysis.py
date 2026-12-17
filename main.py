number = int(input("Введіть невід'ємне ціле число: "))

is_even = (number & 1) == 0
ones_count = number.bit_count()
lowest_bit = number & -number
is_power_of_two = (number > 0) and ((number & (number - 1)) == 0)
binary_form = bin(number)

print("Двійкове подання:", binary_form)
print("Число парне:", is_even)
print("Кількість одиничних бітів:", ones_count)
print("Наймолодший встановлений біт:", lowest_bit)
print("Є степенем двійки:", is_power_of_two)