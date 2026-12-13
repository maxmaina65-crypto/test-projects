action = float(input('Enter the temperature in Degrees Celsius to convert to Fahrenheit or Kelvin: '))
fahrenheit = 32 + (9/5 * action)
kelvin = action + 273.15
print(f"The temperature in Fahrenheit is: {fahrenheit} °F and Kelvin is: {kelvin} K")