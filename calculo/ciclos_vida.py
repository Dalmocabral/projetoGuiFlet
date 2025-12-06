def reduzir_ciclo(n):
    """
    Reduz um número para 1 dígito (1-9), exceto 11 e 22.
    """
    while n > 9 and n not in [11, 22]:
        n = sum(int(digito) for digito in str(n))
    return n

def calcular_ciclo_vida(data_nascimento, destino):
    """
    Calcula os 3 Ciclos de Vida baseados na Data de Nascimento e no Destino.
    Retorna uma lista de listas pronta para a tabela do Flet.
    """
    if not data_nascimento or not destino:
        return []

    try:
        # Extrai Dia, Mês e Ano (Formato DD/MM/AAAA do Flet)
        if "/" in data_nascimento:
            dia, mes, ano = map(int, data_nascimento.split('/'))
        elif "-" in data_nascimento:
            ano, mes, dia = map(int, data_nascimento.split('-'))
        else:
            return []

        # Garante que destino é inteiro
        destino_val = int(destino)

        # --- PRIMEIRO CICLO ---
        # Regra do seu código: 37 - Destino
        idade_fim_c1 = 37 - destino_val
        ano_fim_c1 = ano + idade_fim_c1
        
        # Energia 1: Redução do Mês
        soma_mes = sum(int(d) for d in str(mes))
        energia_c1 = reduzir_ciclo(soma_mes)

        # --- SEGUNDO CICLO ---
        idade_fim_c2 = idade_fim_c1 + 27
        ano_fim_c2 = ano_fim_c1 + 27
        
        # Energia 2: Redução do Dia
        soma_dia = sum(int(d) for d in str(dia))
        energia_c2 = reduzir_ciclo(soma_dia)

        # --- TERCEIRO CICLO ---
        # Energia 3: Redução do Ano de Nascimento
        soma_ano = sum(int(d) for d in str(ano))
        energia_c3 = reduzir_ciclo(soma_ano)

        # Formata os dados para a tabela visual
        # Colunas esperadas: ["Ciclo", "Idade", "Período", "Energia"]
        
        dados_tabela = [
            [
                "Primeiro", 
                f"0 até {idade_fim_c1} anos", 
                f"{mes}/{ano} até {mes}/{ano_fim_c1}", 
                str(energia_c1)
            ],
            [
                "Segundo", 
                f"{idade_fim_c1} até {idade_fim_c2} anos", 
                f"{mes}/{ano_fim_c1} até {mes}/{ano_fim_c2}", 
                str(energia_c2)
            ],
            [
                "Terceiro", 
                f"{idade_fim_c2} em diante", 
                f"{mes}/{ano_fim_c2} até ...", 
                str(energia_c3)
            ]
        ]

        return dados_tabela

    except (ValueError, TypeError):
        return []