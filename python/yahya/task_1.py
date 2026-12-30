car = 1
truck = 4
van = 2

print("Car - £1 per hour  Truck - £4 per hour  Van - £2 per hour")
car_type = input("Enter the vehicle type(car, truck or van):  ")
hours = int(input("Enter the amount of hours your vehicle been parked:  "))


if car_type == "car":
    car_cost = car * hours
    print("You need to pay £", car_cost)

elif car_type == "truck":
    truck_cost = truck * hours
    print("You need to pay £", truck_cost)

else:
    van_cost = van * hours
    print("You need to pay £", van_cost)