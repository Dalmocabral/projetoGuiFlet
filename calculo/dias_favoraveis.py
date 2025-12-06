# Arquivo: calculo/dias_favoraveis.py

def reduzir_estrito(n):
    """
    Reduz um número até sobrar apenas um dígito (1 a 9).
    Não mantém números mestres para este cálculo específico.
    """
    while n > 9:
        n = sum(int(digito) for digito in str(n))
    return n

def calcular_dias_favoraveis(data_nascimento):
    """
    Retorna a lista de dias do mês (1-31) que têm a mesma vibração base do dia de nascimento.
    """
    if not data_nascimento:
        return ""

    try:
        # Extrai o dia (Formatos DD/MM/AAAA ou YYYY-MM-DD)
        if "/" in data_nascimento:
            dia_nasc = int(data_nascimento.split('/')[0])
        elif "-" in data_nascimento:
            dia_nasc = int(data_nascimento.split('-')[2])
        else:
            return "" # Formato inválido

        # 1. Acha a "Base" (redução do dia de nascimento)
        base = reduzir_estrito(dia_nasc)
        
        dias_favoraveis = []

        # 2. Varre todos os dias de um mês (1 a 31)
        for i in range(1, 32):
            if reduzir_estrito(i) == base:
                dias_favoraveis.append(str(i))

        return ", ".join(dias_favoraveis)

    except (ValueError, IndexError):
        return ""