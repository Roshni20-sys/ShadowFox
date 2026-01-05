# In a village, there is a circular pond with a radius of 84 meters.
# Calculate the area of the pond using the formula: Circle Area = π
# r^2. (Use the value 3.14 for π) Bonus Question: If there is exactly
# 1.4 liters of water in a square meter, what is the total amount of
# water in the pond? Print the answer without any decimal point in
# it. Hint: Circle Area = π r^2 Water in the pond = Pond Area Water Per Square Meter

import math

radius = 84
area = math.pi * radius ** 2
print(area)

water_per_square_meter = 1.4
water_in_pond = area * water_per_square_meter
print(water_in_pond)

print(int(water_in_pond))