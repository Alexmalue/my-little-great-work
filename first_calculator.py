#In this file my first work in Python language. This calculates the hidden fee in purchase transactions.

def taxa_escondida(preco_a_vista, parcela, n_parcelas):
    if parcela * n_parcelas <= preco_a_vista:
        return 0.0
    baixo, alto = 0.0, 1.0
    for _ in range(100):
        meio = (baixo + alto) / 2
        valor_hoje = parcela * (1 - (1 + meio) ** -n_parcelas) / meio
        if valor_hoje > preco_a_vista:
            baixo = meio
        else:
            alto = meio
    return (baixo + alto) / 2

preco_a_vista = float(input("Preço à vista: "))
parcela = float(input("Valor da parela: "))
n_parcelas = int(input("Número de parcelas: "))

rendimento = float(input("Rendimento do dinheiro guardado (% ao mês): ")) / 100

taxa = taxa_escondida(preco_a_vista, parcela, n_parcelas)

print(f"Taxa escondida: {taxa:.2%} ao mês")

if taxa > rendimento:
    print("Melhor pagar à vista: a taxa escondida é maior que o rendimento.")
else:
    print("Melhor parcelar: o dinnheiro guardado rende mais que a taxa escondida.")
