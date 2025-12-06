# Arquivo: calculo/motivacao.py
import unicodedata
from calculo.tabelaNumerologica import tabela_numeros, tabela_acentos

def calcular_valor_com_acento(letra):
    """Calcula valor da letra somando base + acentos (Lógica do React traduzida)"""
    if not letra.strip():
        return 0

    # Normaliza: 'Á' vira 'A' + '´'
    normalizado = unicodedata.normalize('NFD', letra)
    
    # O primeiro caractere é a letra base
    letra_base = normalizado[0]
    
    # O restante são os acentos (combining characters)
    acentos = normalizado[1:]

    # Pega valor da base (ex: A=1)
    valor = tabela_numeros.get(letra_base, 0)

    # Soma os acentos
    for acento in acentos:
        # Verifica se o acento está na tabela e soma
        valor += tabela_acentos.get(acento, 0)

    return valor

def is_vogal(letra):
    """Verifica se a letra base é vogal"""
    normalizado = unicodedata.normalize('NFD', letra)
    letra_base = normalizado[0]
    return letra_base in ['A', 'E', 'I', 'O', 'U']

def reduzir_numero(numero):
    """Reduz para 1 dígito, exceto 11 e 22"""
    # Verifica mestres de entrada
    if numero in [11, 22]:
        return numero
        
    while numero >= 10:
        soma = sum(int(digito) for digito in str(numero))
        
        # Verifica mestres durante a redução
        if soma in [11, 22]:
            return soma
            
        numero = soma
        
    return numero

def calcular_motivacao(nome):
    """Função Principal: Soma vogais e reduz"""
    if not nome:
        return ""
    
    # 1. Maiúsculas e remove espaços
    nome_formatado = nome.upper().replace(" ", "")
    
    # 2. Filtra Vogais e Calcula Soma
    soma_vogais = 0
    for letra in nome_formatado:
        if is_vogal(letra):
            soma_vogais += calcular_valor_com_acento(letra)
            
    # 3. Reduz
    return reduzir_numero(soma_vogais)