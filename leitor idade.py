# Leitura da idade em dias
dias = int(raw_input("Digite a idade em dias: "))

# Calculos
anos = dias / 365
meses = (dias % 365) / 30
dias_restantes = (dias % 365) % 30

# Resultado
print "Anos:", anos
print "Meses:", meses
print "Dias:", dias_restantes
