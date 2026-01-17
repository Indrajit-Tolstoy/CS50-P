expre = input()
x,y,z = expre.split()
x = int(x)
z = int(z)
if y == "+":
    print(float(x+z))
elif y == "-":
    print(float(x-z))
elif y == "*":
    print(float(x*z))
if y == "/" and z != 0:
    print(float(x/z))