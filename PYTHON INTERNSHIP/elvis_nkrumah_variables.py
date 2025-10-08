##Exercise 1
name = "Elvis Ofori Nkumah"
age = 23
favourite_programming_lang = "Python"
class_status = True

##Exercise 2
num_1 = 15
num_2 = 4
sum = num_1 + num_2
difference = num_1 - num_2
product = num_1 * num_2
quotient = num_1 // num_2

print('\n---------EXERCISE 2------')
print("The sum of", num_1, "and", num_2, "is", sum)
print("The difference of", num_1, "and", num_2, "is", difference)
print("The product of", num_1, "and", num_2, "is", product)
print("The quotient of", num_1, "and", num_2, "is", quotient)



#Exercise 3: String Manipulation
first_name = "Elvis"
last_name = "Nkrumah"   
full_name = first_name + " " + last_name
print('\n---------EXERCISE 3------')
print("Full Name:", full_name)
print("Uppercase Name:", full_name.upper())
print(f"Hello, my name is {full_name}") 


#Exercise 4: User Input
favourite_food = input("What is your favorite food? ").lower()
number_of_times_eaten = int(input("How many times do you eat it per week? "))
print('\n---------EXERCISE 4------')
print(f"You love {favourite_food} and you eat it {number_of_times_eaten} times a week.")


#Exercise 5: Type Conversion

print('\n---------EXERCISE 5------')
age = "25"
height = 5.8
print(f"\n I am {age} years old and {height} feet tall")

#Exercise 6: Simple Calculator
temp_in_celcius = float(input("Enter temperature in Celsius: "))
temp_in_fahrenheit= (temp_in_celcius * 9/5) + 32

print('\n---------EXERCISE 6------')
print(f"Temperture in Celsius is: {temp_in_celcius}°C")
print(f"Temperture in Fahrenheit is: {temp_in_fahrenheit}°F")
