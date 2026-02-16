num = 0
while True:
    num = int(input('quer ver a tabuada de qual número? '))
    if num > 0:
        for c in range(1, 11):
            tabuada = c * num
            print(f'{num} X {tabuada} = {c}')
    else:
        break

