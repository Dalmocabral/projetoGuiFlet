# Arquivo: calculo/missao.py

def calcular_missao(destino, expressao):
    """
    Missão = Destino + Expressão.
    Reduz para 1 dígito, preservando 11 e 22.
    """
    # Verifica se os valores são válidos (não são vazios ou 0)
    if not destino or not expressao:
        return ""

    # 1. Soma inicial
    soma = destino + expressao

    # 2. Redução mantendo Mestres (11 e 22)
    while soma >= 10 and soma not in [11, 22]:
        soma = sum(int(digito) for digito in str(soma))

    return soma