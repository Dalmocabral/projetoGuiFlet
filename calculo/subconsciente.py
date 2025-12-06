# Arquivo: calculo/subconsciente.py

def calcular_subconsciente(texto_licoes):
    """
    Calcula o número do Subconsciente.
    Fórmula: 9 - Quantidade de Lições Cármicas.
    """
    # Se não tem texto ou é "Nenhuma", significa 0 lições.
    # Logo: 9 - 0 = 9
    if not texto_licoes or texto_licoes == "Nenhuma":
        return 9

    # Se o texto for "3, 6, 8", quebramos nas vírgulas para contar
    # split(',') cria uma lista ['3', ' 6', ' 8']
    lista = texto_licoes.split(',')
    qtd_licoes = len(lista)
    
    return 9 - qtd_licoes