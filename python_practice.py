lenght = int(input('Enter lenght of the rectanlge : '))
breadth = int(input('Enter breadth of the rectanlge : '))

if lenght < 0 or breadth < 0:
    print('Lenght or breadth cannot be negative numbers !!! ')
else:
    area = lenght * breadth
    print('Area of the Rectangle is : ' , area, "cm^2")
