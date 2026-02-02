#temperature converter
print("temperature converter\n\n")
print("""choose your conversion:::\t \n\n\n\t1:\" Celsius to Kelvin\"
\t2:\" Kelvin to Celsius\"
\t3:\" Fahrenheit to Celsius\"
\t4:\" Celsius to Fahrenheit\" 
\t5:\" Fahrenheit to Kelvin\"""")
print(""" \n\n\n\n\t***note-> Here we are using 273.15 as a conversion value\t\n\n\n\n""")  
#choose your option
option = int(input("enter your option\n"))
t= float(input("\nenter temperature\"only number\"\n"))
match option:
    case 1:
        print("\nCelsius to Kelvin")
        print(t+273.15)
    case 2:
        print("Kelvin to Celsius")
        print(t-273.15)
    case 3:
        print("Fahrenheit to Celsius")
        print(((5/9)*(t-32)))
    case 4:
        print("Celsius to Fahrenheit")
        print(((9/5)*t+32))
    case 5:
        print("Fahrenheit to Kelvin")
        print(((5/9)*(t-32))+273)# problem detected
         
    case _:
        print("wrong option")
