preco = float(input('Digite o valor do produto:\n'))
desconto = preco * 0.05
precoNovo = preco - desconto
print('O produto de R${:.2f} com desconto de 5% sai por R${:.2f}'.format(preco, precoNovo))