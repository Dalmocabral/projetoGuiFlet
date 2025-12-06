def somar_digitos(n):
    """Soma os dígitos de um número."""
    return sum(int(d) for d in str(n))

def reduzir_numero(n):
    """Reduz a um dígito (1-9), preservando 11 e 22."""
    while n > 9 and n not in [11, 22]:
        n = somar_digitos(n)
    return n

def calcular_momentos_decisivos(data_nascimento, destino):
    """
    Calcula os 4 Momentos Decisivos.
    Retorna uma lista formatada para a tabela do Flet.
    """
    if not data_nascimento or not destino:
        return []

    try:
        # Extrai Dia, Mês e Ano (Formato DD/MM/AAAA)
        if "/" in data_nascimento:
            dia, mes, ano = map(int, data_nascimento.split('/'))
        elif "-" in data_nascimento:
            ano, mes, dia = map(int, data_nascimento.split('-')) # Caso venha ISO
        else:
            return []

        destino_val = int(destino)

        # --- 1º MOMENTO DECISIVO ---
        # Energia: Dia + Mês
        primeiro_momento = reduzir_numero(dia + mes)
        
        # Tempo: 0 até (37 - Destino)
        idade_fim_1 = 37 - destino_val
        ano_fim_1 = ano + idade_fim_1

        # --- 2º MOMENTO DECISIVO ---
        # Energia: Dia + Soma(Ano)
        segundo_momento = reduzir_numero(dia + somar_digitos(ano))
        
        # Tempo: +9 anos
        idade_fim_2 = idade_fim_1 + 9
        ano_fim_2 = ano_fim_1 + 9

        # --- 3º MOMENTO DECISIVO ---
        # Energia: 1º Momento + 2º Momento
        terceiro_momento = reduzir_numero(primeiro_momento + segundo_momento)
        
        # Tempo: +9 anos
        idade_fim_3 = idade_fim_2 + 9
        ano_fim_3 = ano_fim_2 + 9

        # --- 4º MOMENTO DECISIVO ---
        # Energia: Mês + Soma(Ano)
        quarto_momento = reduzir_numero(mes + somar_digitos(ano))
        
        # Tempo: Em diante

        # Formata para a tabela: [Energia, Idade, Período]
        return [
            [str(primeiro_momento), f"0 até {idade_fim_1} anos", f"{ano} a {ano_fim_1}"],
            [str(segundo_momento), f"{idade_fim_1} até {idade_fim_2} anos", f"{ano_fim_1} a {ano_fim_2}"],
            [str(terceiro_momento), f"{idade_fim_2} até {idade_fim_3} anos", f"{ano_fim_2} a {ano_fim_3}"],
            [str(quarto_momento), f"{idade_fim_3} anos em diante", f"{ano_fim_3} em diante"]
        ]

    except (ValueError, TypeError):
        return []