# Arquivo: calculo/ano_pessoal.py
from datetime import date

def calcular_ano_pessoal(data_nascimento):
    """
    Calcula o Ano Pessoal baseado na data de hoje e no aniversário.
    Muda apenas no dia do aniversário.
    """
    if not data_nascimento or len(data_nascimento) < 10:
        return ""

    try:
        # Flet manda DD/MM/AAAA. Vamos separar.
        partes = data_nascimento.split('/')
        if len(partes) != 3:
            return ""
            
        dia_nasc = int(partes[0])
        mes_nasc = int(partes[1])
        
        # Data de Hoje
        hoje = date.today()
        ano_atual = hoje.year
        
        # Verifica se já fez aniversário este ano
        # (Mês atual > Mês nasc) OU (Mesmo mês E Dia atual >= Dia nasc)
        ja_fez_aniversario = (hoje.month > mes_nasc) or \
                             (hoje.month == mes_nasc and hoje.day >= dia_nasc)
        
        # Define o Ano Vigente para o cálculo
        ano_vigente = ano_atual if ja_fez_aniversario else (ano_atual - 1)
        
        # Soma: Dia Nasc + Mês Nasc + Ano Vigente
        # Ex: 08 + 12 + 2024 -> somar dígitos 0+8+1+2+2+0+2+4
        string_calculo = f"{dia_nasc}{mes_nasc}{ano_vigente}"
        
        soma = sum(int(digito) for digito in string_calculo)
        
        # Redução Estrita (1 a 9)
        while soma >= 10:
            soma = sum(int(digito) for digito in str(soma))
            
        return soma

    except ValueError:
        return ""