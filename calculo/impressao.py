# Arquivo: calculo/impressao.py
import unicodedata
from calculo.motivacao import is_vogal, calcular_valor_com_acento

def calcular_impressao(nome):
    if not nome:
        return ""

    # 1. Formatar nome (Maiúsculo e sem espaços)
    nome_formatado = nome.upper().replace(" ", "")
    
    soma_consoantes = 0
    
    # 2. Iterar letra por letra
    for letra in nome_formatado:
        # A lógica é: Se NÃO for vogal e for uma letra (ignora números/símbolos), é consoante
        if letra.isalpha() and not is_vogal(letra):
            # Usa a mesma função da motivação para garantir que pegamos o valor correto
            # (Inclusive 'Ç' ou acentos se houver em consoantes)
            soma_consoantes += calcular_valor_com_acento(letra)
            
    # 3. Redução Estrita (Conforme seu código React)
    # Loop enquanto for maior ou igual a 10 (não preserva 11 ou 22)
    numero = soma_consoantes
    while numero >= 10:
        soma = 0
        for digito in str(numero):
            soma += int(digito)
        numero = soma
        
    return numero