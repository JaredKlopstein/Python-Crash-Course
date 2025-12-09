def addition():
    while True:
        try:
            num1 = int(input('Enter first number: '))
            num2 = int(input('Enter second number: '))
            answer = num1 + num2
            print(f"The answer is {answer}")
        except ValueError:
            print('That is not a number!')
    

addition()