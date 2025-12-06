# Arquivo: calculo/harmonico.py
from calculo.tabelaNumerologica import numeros_harmonicos

def calcular_numero_harmonico(data_nascimento):
    """
    Baseado no Dia de Nascimento reduzido (1-9).
    Retorna os números harmônicos correspondentes.
    """
    if not data_nascimento:
        return ""

    try:
        # Pega apenas o dia (considerando formato DD/MM/AAAA do Flet)
        # Se vier com barras
        if "/" in data_nascimento:
            dia_str = data_nascimento.split('/')[0]
        # Se vier com traços (caso raro no seu app atual, mas bom prevenir)
        elif "-" in data_nascimento:
            dia_str = data_nascimento.split('-')[2] # YYYY-MM-DD
        else:
            return ""

        # Converte para inteiro
        dia = int(dia_str)

        # Redução para 1 único dígito (1 a 9)
        # Ex: Dia 29 -> 2+9=11 -> 1+1=2
        numero_base = dia
        while numero_base > 9:
            numero_base = sum(int(digito) for digito in str(numero_base))

        # Busca na tabela
        lista_harmonicos = numeros_harmonicos.get(numero_base, [])

        if not lista_harmonicos:
            return "Nenhum"

        # Formata como string: "2, 7, 9"
        return ", ".join(str(n) for n in lista_harmonicos)

    except (ValueError, IndexError):
        return ""