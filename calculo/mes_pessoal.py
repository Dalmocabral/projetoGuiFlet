# Arquivo: calculo/mes_pessoal.py
from datetime import date
from calculo.ano_pessoal import calcular_ano_pessoal

def reduzir_numero(numero):
    """Reduz para 1 a 9"""
    while numero >= 10:
        numero = sum(int(digito) for digito in str(numero))
    return numero

def calcular_previsao_meses(data_nascimento):
    """
    Gera a lista de Meses Pessoais começando do mês atual (Automático).
    Retorna uma string formatada para o campo de texto.
    """
    if not data_nascimento or len(data_nascimento) < 10:
        return ""

    try:
        # 1. Pega o dia e mês do aniversário
        partes = data_nascimento.split('/')
        if len(partes) != 3: return ""
        mes_aniversario = int(partes[1])

        # 2. Configura data de hoje (Início Automático)
        hoje = date.today()
        mes_inicial = hoje.month
        ano_loop = hoje.year

        # 3. Calcula o Ano Pessoal base
        # Nota: O Ano Pessoal muda no aniversário.
        # Para simplificar conforme seu React, vamos usar o calculado atualmente
        ano_pessoal_base = calcular_ano_pessoal(data_nascimento)
        if ano_pessoal_base == "": return ""
        ano_pessoal = int(ano_pessoal_base)

        meses_nomes = [
            "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
            "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
        ]

        resultados = []
        m = mes_inicial
        contador = 0

        # Gera previsão para os próximos 12 meses (ou 24 conforme sua lógica)
        # Vamos limitar a 12 para ficar um visual limpo na tela, mas pode aumentar
        while contador < 12:
            # Cálculo: Ano Pessoal + Mês do Calendário
            soma = ano_pessoal + m
            mes_pessoal = reduzir_numero(soma)

            nome_mes = meses_nomes[m - 1]
            
            # Formatação: "Dezembro/2025 - 4"
            linha = f"{nome_mes}/{ano_loop} — {mes_pessoal}"
            resultados.append(linha)

            # Controle do Loop (Fidelidade ao seu React)
            # Se chegarmos no mês do aniversário no próximo ano, o ciclo muda.
            # Aqui vamos apenas listar sequencialmente.
            
            m += 1
            if m > 12:
                m = 1
                ano_loop += 1
            
            contador += 1

        return "\n".join(resultados)

    except ValueError:
        return ""
    
    
    
def calcular_mes_pessoal_unico(data_nascimento, mes_interesse=None):
    """
    Calcula a vibração de um único mês.
    Se mes_interesse for None, usa o mês atual.
    """
    if not data_nascimento: return ""
    
    from datetime import date
    hoje = date.today()
    
    # Define o mês (Se veio do dropdown usa ele, senão usa hoje)
    try:
        mes_calc = int(mes_interesse) if mes_interesse else hoje.month
    except ValueError:
        mes_calc = hoje.month
        
    # Precisa do Ano Pessoal para calcular o Mês Pessoal
    # Mês Pessoal = Reduzir(Ano Pessoal + Mês Calendário)
    ano_pessoal = calcular_ano_pessoal(data_nascimento)
    
    if ano_pessoal == "": return ""
    
    soma = int(ano_pessoal) + mes_calc
    return reduzir_numero(soma)