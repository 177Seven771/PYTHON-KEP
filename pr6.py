import math

Area = {
    'Circle': (lambda r: math.pi*r*r),
    'Rectangle': (lambda a, b: a*b),
    'Trapezoid': (lambda a, b, h: (a+b)*h/2.0)
}

print('Area of circle=', Area['Circle'](2))
print('Area of rectangle =', Area['Rectangle'](10, 13))

areaTrap = Area['Trapezoid'](7,5,3)
print('Area of trapezoid =', areaTrap)