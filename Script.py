import math

a, b, c = map(int, input("Enter coefficients a b c: ").split())

discriminate = (b**2) - (4*a*c)

def isPerfectSquare(num):
    if discriminate < 0:
      return False
    root = math.isqrt(num)
    return root * root == (num)


if discriminate == 0:
  print("One solution, Rational number. discriminate:", discriminate)

elif discriminate > 0:
    if isPerfectSquare(discriminate):
      print("Two real number solutions, Rational numbers. discriminate:", discriminate)
    else:
       print("Two real number solutions, irrational numbers. discriminate:", discriminate)

elif discriminate < 0:
  print("Two different imaginary-number solutions, Complex conjugates. discriminate:", discriminate)

#find out how to square positive discriminate and determine if it's a perfect square