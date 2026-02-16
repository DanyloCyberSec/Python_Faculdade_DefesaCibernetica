def taximetro(distancia, multiplicador=1):
# o valor atribuido ao "multiplicador" entra como default, caso não haja entrada desse valor pelo usuário.
    largada = 3
    km_rodado = 2
    valor = (largada + distancia * km_rodado) * multiplicador
    return valor


pagamento = taximetro(3.5)
print(pagamento)
