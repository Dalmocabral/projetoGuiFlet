from calculo.tabelaNumerologica import dados_harmonia

def reduzir_para_base_harmonia(missao):
    """
    Reduz a missão para um dígito (1-9) para consulta na tabela.
    Regra específica: 11 vira 2, 22 vira 4.
    """
    try:
        n = int(missao)
        
        # Tratamento específico dos mestres para Harmonia
        if n == 11: return 2
        if n == 22: return 4
        
        # Redução normal se for > 9 e não for mestre (ou se sobrou algo estranho)
        while n > 9:
            n = sum(int(d) for d in str(n))
        return n
    except (ValueError, TypeError):
        return 0

def calcular_harmonia(missao):
    """
    Retorna o dicionário de harmonia baseado na Missão.
    """
    if not missao: return None

    base = reduzir_para_base_harmonia(missao)
    
    # Busca na lista (o numero na lista é inteiro 1-9)
    # next() retorna o primeiro item que satisfaz a condição
    dados = next((item for item in dados_harmonia if item["numero"] == base), None)
    
    return dados