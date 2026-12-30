degrees1 = int(input("Enter the first Fahrenheit degree:  "))
degrees2 = int(input("Enter the second Fahrenheit degree:  "))
degrees3 = int(input("Enter the third Fahrenheit degree:  "))


def fahrenheit_to_celsius(fahrenheit):
  return (fahrenheit - 32) * 5 / 9

print(fahrenheit_to_celsius(degrees1)," Degrees celsius")
print(fahrenheit_to_celsius(degrees2)," Degrees celsius")
print(fahrenheit_to_celsius(degrees3)," Degrees celsius")