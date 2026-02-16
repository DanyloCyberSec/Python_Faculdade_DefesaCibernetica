velo = float(input('Digite a velocidade do carro em km: \n'))
if velo > 80:
    lim = velo - 80
    multa = (velo - 80)*7
    print('Sua velocidade foi de {}km/h, você passou {}km/h do limite, sua multa será de R${:.2f}' .format(velo, lim, multa))
else:
    print('Sua velocidade estava dentro do limite, parabéns! ')
