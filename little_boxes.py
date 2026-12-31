renda = float(input("Digite sua renda mensal: ", ))
print(f"Renda mensal: R$ {renda:.2f}")
necessidades = renda * 0.5
print(f"Necessidades básicas: R$ {necessidades:.2f}")
liberdade = renda * 0.1
print(f"Liberdade: R$ {liberdade:.2f}")
diversao = renda * 0.1
print(f"Diversão: R$ {diversao:.2f}")
doacao = renda * 0.1
print(f"Doações: R$ {doacao:.2f}")
despesas = renda * 0.1
print(f"Despesas de longo prazo: R$ {despesas:.2f}")
instrucao = renda * 0.1
print(f"Instrução financeira: R$ {instrucao:.2f}")
total = necessidades + liberdade + diversao + doacao + despesas + instrucao
print(f"Total: R$ {total:.2f}")
