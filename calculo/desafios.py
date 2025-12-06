def reduzir_desafio(n):
    """
    Reduz um número para 1 único dígito (1-9).
    """
    while n > 9:
        n = sum(int(digito) for digito in str(n))
    return n

def calcular_desafios(data_nascimento, dados_ciclos):
    """
    Calcula os 3 Desafios.
    Precisa dos 'dados_ciclos' (lista gerada anteriormente) para pegar os períodos.
    """
    if not data_nascimento or not dados_ciclos:
        return []

    try:
        # Extrai Dia, Mês e Ano
        if "/" in data_nascimento:
            dia, mes, ano = map(int, data_nascimento.split('/'))
        elif "-" in data_nascimento:
            ano, mes, dia = map(int, data_nascimento.split('-'))
        else:
            return []

        # Redução dos componentes da data a um dígito
        red_dia = reduzir_desafio(dia)
        red_mes = reduzir_desafio(mes)
        red_ano = reduzir_desafio(ano)

        # --- PRIMEIRO DESAFIO ---
        # Fórmula: |Dia - Mês|
        # Período: Igual ao do Primeiro Ciclo
        desafio1 = abs(red_dia - red_mes)
        periodo1 = dados_ciclos[0][2] # Pega a coluna 2 (Período) da linha 0

        # --- SEGUNDO DESAFIO ---
        # Fórmula: |Dia - Ano|
        # Período: Igual ao do Segundo Ciclo
        desafio2 = abs(red_dia - red_ano)
        periodo2 = dados_ciclos[1][2] # Pega a coluna 2 (Período) da linha 1

        # --- TERCEIRO DESAFIO (PRINCIPAL) ---
        # Fórmula: |Desafio 1 - Desafio 2|
        # Período: Igual ao do Terceiro Ciclo
        desafio3 = abs(desafio1 - desafio2)
        periodo3 = dados_ciclos[2][2] # Pega a coluna 2 (Período) da linha 2

        # Formata para a tabela do Flet
        # Colunas esperadas: ["Desafio", "Valor", "Período"]
        return [
            ["Primeiro Desafio", str(desafio1), periodo1],
            ["Segundo Desafio", str(desafio2), periodo2],
            ["Terceiro Desafio", str(desafio3), periodo3]
        ]

    except (ValueError, IndexError):
        return []