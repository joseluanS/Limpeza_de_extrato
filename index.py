entrada = input().split()

transacoes_unicas = []


for item in entrada:
    if item not in transacoes_unicas:
        transacoes_unicas.append(item)

print(' '.join(transacoes_unicas))

