dias = int(input("quantidade de dias:"))
horas = int(input("quantidade de horas:"))
minutos = int(input("quantidade de minutos:"))
segundos = int(input("quantidade de segundos:"))
minutos = minutos * 60
horas = horas * 60 * 60
dias = dias * 24 * 60 * 60
soma = dias + horas + minutos + segundos
print("total de segundos:", soma)