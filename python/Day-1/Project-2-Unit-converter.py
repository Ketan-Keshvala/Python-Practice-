"""
Project 2: Unit Converter
Converts temperature (C-> F -> K)
Disstance (km -> miles -> Meter)
and Voltage divider Converter (Vout -> Vin -> R1 -> R2)"""

# --- Temperature Converter ---
temp_celsius = 37.0 # body temperature in Celsius

temp_fahrenheit = (temp_celsius * 9/5) + 32
temp_kelvin = temp_celsius + 273.15

print("=== Temperature ===")
print("celsius:", temp_celsius, "°C")
print("fahrenheit:", temp_fahrenheit, "°F")
print("kelvin:", temp_kelvin, "K")

# --- Distance Converter ---
distance_km = 5.0 # distance in kilometers
distance_miles = distance_km * 0.621371
distance_meters = distance_km * 1000

print("\n=== Distance ===")
print("kilometers:", distance_km, "km")
print("miles:", distance_miles, "mi")
print("meters:", distance_meters, "m")

# --- Voltage Divider Converter ---
vin = 12.0 # input voltage in volts
r1 = 1000.0 # resistance R1 in ohms
r2 = 2000.0 # resistance R2 in ohms
vout = vin * (r2 / (r1 + r2))

print("\n=== Voltage Divider ===")
print("input voltage:", vin, "V")
print("resistance R1:", r1, "Ω")
print("resistance R2:", r2, "Ω")
print("output voltage:", vout, "V")
