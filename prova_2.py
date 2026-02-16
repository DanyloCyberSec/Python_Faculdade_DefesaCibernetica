# preco_unitario = float(input("preço unitário: \n"))
# quantidade = int(input("digite a quantidade: \n"))
# preco_total = (preco_unitario*quantidade )
# porcentagem = preco_total/100
# if quantidade > 20:
# 	preco_final = preco_total - 15*porcentagem
#
# print(preco_final, preco_unitario, porcentagem, quantidade)
#


def calcula_preco_final(preco_unitario, quantidade):
	quantidade = int(input("digite a quantidade: \n"))
	preco_unitario = float(input("preço unitário: \n"))
	preco_total = (preco_unitario*quantidade)
	porcentagem = preco_total/100
	if quantidade <= 5:
		valor_final = preco_total
	elif quantidade <= 10:
		valor_final = preco_total - 5*porcentagem
	elif quantidade <= 20:
		valor_final = preco_total - 10*porcentagem
	else:
		valor_final = preco_total - 15*porcentagem

	preco_final = valor_final
	return preco_final
