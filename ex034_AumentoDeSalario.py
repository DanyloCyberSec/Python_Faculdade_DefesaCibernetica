sal = float(input('Digite o seu salário atual:  \n'))
if sal < 1250:
    au1 = (sal/100)*15
    sal1 = au1 + sal
    print('Seu aumento foi de 15% (R${:.2f}) e seu novo salário é R${:.2f}' .format(au1, sal1))
else:
    au2 = (sal/100)*10
    sal2 = sal + au2
    print('Seu amento foi de 10% (R${:.2f}) e seu novo salário é R${:.2f}.' .format(au2, sal2))
