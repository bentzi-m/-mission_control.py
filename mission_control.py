name = "ben"
mission = 1234
distance = 50.5
activ = True
travel_distance  = distance*2
fuel_usage = 10
fuel_consumed = travel_distance*fuel_usage
total_fuel = 1500
remaining_fuel = total_fuel-fuel_consumed
secends = int(input("enter secends: " ))
hours = secends//3600
minuts = secends%3600//60
input_secends = secends%3600%60
kilometers = float(input("Enter kilometers: "))
miles = kilometers * 0.621371
new_name = input("enter name: ")
print(name,new_name)