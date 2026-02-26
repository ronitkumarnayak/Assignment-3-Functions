import math
num=float(input("Enter a number: "))
if num<= 0:
    print("Square root and logarithm are defined only for positive numbers")
else:
    square_root=math.sqrt(num)
    natural_log=math.log(num)
    sine_value=math.sin(num)

    print("Square root:",square_root)
    print("Natural logarithm (log base e):",natural_log)
    print("Sine (in radius):",sine_value)