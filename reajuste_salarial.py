sal = float(input("Informe o salário atual:"))
reaj = float(input("Informe o percentual de reajuste:"))
novosal = sal * ((reaj / 100) + 1)
print("Novo salário:", novosal)