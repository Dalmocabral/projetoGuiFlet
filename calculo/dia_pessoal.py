# Arquivo: calculo/dia_pessoal.py
from datetime import date
from calculo.ano_pessoal import calcular_ano_pessoal

def reduzir_numero(numero):
    """Reduz para 1 a 9 (Ciclos temporais geralmente usam redução estrita)"""
    while numero >= 10:
        numero = sum(int(digito) for digito in str(numero))
    return numero

def calcular_dia_pessoal(data_nascimento, mes_interesse=None, dia_interesse=None):
    """
    Calcula o Dia Pessoal.
    Se mes_interesse ou dia_interesse forem None, usa a data de hoje.
    """
    if not data_nascimento:
        return ""

    # 1. Define Mês e Dia de Interesse (Automático ou Manual)
    hoje = date.today()
    
    try:
        # Se veio do dropdown, tenta converter pra int. Se não, usa hoje.
        mes_calc = int(mes_interesse) if mes_interesse else hoje.month
        dia_calc = int(dia_interesse) if dia_interesse else hoje.day
    except ValueError:
        # Caso venha algum lixo, garante o dia de hoje
        mes_calc = hoje.month
        dia_calc = hoje.day

    # 2. Precisa do Ano Pessoal para começar
    # (Reutilizamos a função que já criamos antes)
    ano_pessoal = calcular_ano_pessoal(data_nascimento)
    
    if ano_pessoal == "":
        return ""
        
    # 3. Calcula o Mês Pessoal: Reduzir(Ano Pessoal + Mês de Interesse)
    # Nota: O Ano Pessoal já vem calculado considerando o aniversário deste ano
    soma_mes = int(ano_pessoal) + mes_calc
    mes_pessoal = reduzir_numero(soma_mes)
    
    # 4. Calcula o Dia Pessoal: Reduzir(Mês Pessoal + Dia de Interesse)
    soma_dia = mes_pessoal + dia_calc
    dia_pessoal = reduzir_numero(soma_dia)

    return dia_pessoal