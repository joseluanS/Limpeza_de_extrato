# O Desafio

O Banco ByteSafe é conhecido por sua eficiência digital, mas recentemente um bug no sistema causou a duplicação de algumas transações em seu extrato online. Como analista de dados, você foi encarregado de criar uma ferramenta para identificar e remover essas inconsistências.

Sua missão é garantir que cada transação apareça apenas uma vez, mantendo obrigatoriamente a ordem da primeira ocorrência.

## 📋 Regras de Negócio

- **Unicidade:** Remover identificadores duplicados.
- **Ordenação:** Manter a posição original da primeira vez que o ID apareceu.
- **Restrição:** Não utilize bibliotecas externas para manipulação de listas ou conjuntos (como o set do Python, se o objetivo for testar lógica de busca/iteração pura).
- **Formato:** A entrada e a saída devem ser strings separadas por espaço.

## 📥 Entrada

Uma única linha contendo identificadores de transações (caracteres alfanuméricos) separados por espaço.

Exemplo:
```
TRX102 TRX405 TRX102 TRX900 TRX405
```

## 📤 Saída

Uma única linha contendo os identificadores de transações, sem repetições, na ordem em que apareceram pela primeira vez.

Exemplo:
```
TRX102 TRX405 TRX900
```
