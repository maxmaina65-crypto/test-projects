print ('CALCULATOR DEMO')

action = input ('Enter your operation: Addition, Subtraction, Multiplication, Division, Exponentiation, Moduli, Area, Perimeter, Exit: ')
action = action.strip().title()
match action:
    case 'Addition':
        numbers = []
        
        for i in range(5):
            number = input('Enter a number (or press Enter to finish): ')
            if number == '':
                break
            numbers.append(float(number))      
        if len(numbers) == 1:
            print('Add another number')

        else:
            result = sum(numbers)
            print('The result is:', result )  
            opinion = input('Do you want to perform another operation? (yes/no): ').strip().lower()
            if opinion == 'yes':
                # Restart the calculator
                exec(open(__file__).read())
            elif opinion == 'no':
                print('Exiting the calculator. Goodbye!')
            else:
                print('Invalid input. Exiting the calculator. Goodbye!')
                
        
    case 'Subtraction':
        numbers = []
        for i in range(3):
            number = input('Enter a number (or press Enter to finish): ')
            if number == '':
                break
            numbers.append(float(number))
        if len(numbers) == 1:
            print('Add another number')
        else:
            result = numbers[0] - sum(numbers[1:])
            print('The result is:', result)    
            opinion = input('Do you want to perform another operation? (yes/no): ').strip().lower()
            if opinion == 'yes':
                # Restart the calculator
                exec(open(__file__).read())
            elif opinion == 'no':
                print('Exiting the calculator. Goodbye!')
            else:
                print('Invalid input. Exiting the calculator. Goodbye!')
                        

    case 'Multiplication':
        numbers = []
        for i in range(5):
            number = input('Enter a number (or press Enter to finish): ')
            if number == '':
                break
            numbers.append(float(number))
        if len(numbers) == 1:
            print('Add another number')
        else:
            result = 1
            for num in numbers:
                result *= num
            print('The result is:', result)
            opinion = input('Do you want to perform another operation? (yes/no): ').strip().lower()
            if opinion == 'yes':
                # Restart the calculator
                exec(open(__file__).read())
            elif opinion == 'no':
                print('Exiting the calculator. Goodbye!')
            else:
                print('Invalid input. Exiting the calculator. Goodbye!')


    case 'Division':
        numbers=[]
        for i in range(3):
            number = input('Enter a number (or press Enter to finish): ')
            if number == '':
                break
            numbers.append(float(number))
        if len(numbers) == 1:
            print('Add another number')
        else:
            result = numbers[0]
            for num in numbers[1:]:
                    if num == 0:
                        print('Error: Division by zero is not allowed.')
                        break
                    result /= num
            else:
                print('The result is:', result)
                opinion = input('Do you want to perform another operation? (yes/no): ').strip().lower()
                if opinion == 'yes':
                    # Restart the calculator
                    exec(open(__file__).read())
                elif opinion == 'no':
                    print('Exiting the calculator. Goodbye!')
                else:
                    print('Invalid input. Exiting the calculator. Goodbye!')


    case 'Exponentiation':
        base = float(input('Enter the base number: '))
        exponent = float(input('Enter the exponent: '))
        if base < 0 and exponent % 1 != 0:
            print('Warning: The result is a complex number.')
        elif base == 0 and exponent <= 0:
            print('Warning: The result is undefined (0 raised to a non-positive exponent).')
       
        else:
            result = base ** exponent
            print('The result is:', result)
            opinion = input('Do you want to perform another operation? (yes/no): ').strip().lower()
            if opinion == 'yes':
                # Restart the calculator
                exec(open(__file__).read())
            elif opinion == 'no':
                print('Exiting the calculator. Goodbye!')
            else:
                print('Invalid input. Exiting the calculator. Goodbye!')


    case 'Moduli':
        number1 = float(input('Enter the first number: '))         
        number2 = float(input('Enter the second number: '))
        if number2 == 0:
            print('Error: Moduli by zero is not allowed.')
        else:
            result = number1 % number2
            print('The result is:', result)
            opinion = input('Do you want to perform another operation? (yes/no): ').strip().lower()
            if opinion == 'yes':
                # Restart the calculator
                exec(open(__file__).read())
            elif opinion == 'no':
                print('Exiting the calculator. Goodbye!')
            else:
                print('Invalid input. Exiting the calculator. Goodbye!')


    case 'Area':
        shape = input('Enter the shape (Circle, Rectangle, Triangle): ').strip().title()
        match shape:
            case 'Circle':
                radius = float(input('Enter the radius: '))
                area = 3.14159265358980 * radius ** 2
                print('The area of the circle is:', area)
            case 'Rectangle':
                length = float(input('Enter the length: '))
                width = float(input('Enter the width: '))
                area = length * width
                print('The area of the rectangle is:', area)
            case 'Triangle':
                base = float(input('Enter the base: '))
                height = float(input('Enter the height: '))
                area = 0.5 * base * height
                print('The area of the triangle is:', area)

        opinion = input('Do you want to perform another operation? (yes/no): ').strip().lower()
        if opinion == 'yes':
            # Restart the calculator
            exec(open(__file__).read())
        elif opinion == 'no':
            print('Exiting the calculator. Goodbye!')
        else:
            print('Invalid input. Exiting the calculator. Goodbye!')
        

    case 'Perimeter':
        shape = input('Enter the shape (Circle, Rectangle, Triangle): ').strip().title()
        match shape:
            case 'Circle':
                radius = float(input('Enter the radius: '))
                perimeter = 2 * 3.14159265358980 * radius
                print('The perimeter of the circle is:', perimeter)

            case 'Rectangle':
                length = float(input('Enter the length: '))         
                width = float(input('Enter the width: '))
                perimeter = 2 * (length + width)    
                print('The perimeter of the rectangle is:', perimeter)

            case 'Triangle':
                side1 = float(input('Enter the length of side 1: '))
                side2 = float(input('Enter the length of side 2: '))
                side3 = float(input('Enter the length of side 3: '))
                perimeter = side1 + side2 + side3
                print('The perimeter of the triangle is:', perimeter)
        opinion = input('Do you want to perform another operation? (yes/no): ').strip().lower()
        if opinion == 'yes':
            # Restart the calculator
            exec(open(__file__).read())
        elif opinion == 'no':
            print('Exiting the calculator. Goodbye!')
        else:
            print('Invalid input. Exiting the calculator. Goodbye!')

    case 'Exit':
        print('Exiting the calculator. Goodbye!')
         
    case _:
        print('Invalid operation. Please try again.')
