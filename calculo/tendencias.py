# Arquivo: calculo/tendencias.py
import unicodedata
from calculo.tabelaNumerologica import tabela_numeros

def calcular_tendencias_ocultas(nome):
    """
    Conta a frequência de cada número no nome.
    Se aparecer 3 vezes ou mais, é uma Tendência Oculta.
    """
    if not nome:
        return 'Nenhuma'

    contagem = {}

    # Normaliza: Maiúsculo e sem espaços
    nome_processado = nome.upper().replace(" ", "")

    for letra in nome_processado:
        # Separa o acento da letra (Ex: 'Á' vira 'A')
        normalizado = unicodedata.normalize('NFD', letra)
        letra_base = normalizado[0]

        # Se a letra base tem um número válido (1-9)
        if letra_base in tabela_numeros:
            valor = tabela_numeros[letra_base]
            if 1 <= valor <= 9:
                # Incrementa a contagem desse número
                contagem[valor] = contagem.get(valor, 0) + 1

    # Filtra apenas os que apareceram 3x ou mais
    tendencias = []
    for numero, qtd in contagem.items():
        if qtd >= 3:
            tendencias.append(numero)

    if not tendencias:
        return 'Nenhuma'

    # Ordena para ficar bonito (1, 3, 5...)
    tendencias.sort()
    return ", ".join(str(num) for num in tendencias)