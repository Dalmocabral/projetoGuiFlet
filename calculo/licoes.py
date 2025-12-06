# Arquivo: calculo/licoes.py
import unicodedata
from calculo.tabelaNumerologica import tabela_numeros

def calcular_licoes_carmicas(nome):
    """
    Identifica quais números de 1 a 9 NÃO estão presentes no nome.
    """
    if not nome:
        return 'Nenhuma'

    numeros_presentes = set()

    # Normaliza: Maiúsculo e sem espaços
    nome_processado = nome.upper().replace(" ", "")

    for letra in nome_processado:
        # Separa o acento da letra (Ex: 'Á' vira 'A')
        # Isso garante que Á conte como 1, É conte como 5, etc.
        normalizado = unicodedata.normalize('NFD', letra)
        letra_base = normalizado[0]

        # Se a letra base tem um número, adicionamos ao conjunto
        if letra_base in tabela_numeros:
            valor = tabela_numeros[letra_base]
            if 1 <= valor <= 9:
                numeros_presentes.add(valor)

    # Conjunto de todos os números possíveis (1 a 9)
    todos_numeros = set(range(1, 10))

    # A diferença são os números que FALTAM
    licoes = todos_numeros - numeros_presentes

    if not licoes:
        return 'Nenhuma'

    # Ordena e formata como string "3, 6, 8"
    lista_ordenada = sorted(list(licoes))
    return ", ".join(str(num) for num in lista_ordenada)