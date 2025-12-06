# Arquivo: calculo/expressao.py
import unicodedata
from calculo.tabelaNumerologica import tabela_numeros, tabela_acentos

def calcular_valor_unificado(letra):
    """
    Calcula o valor de qualquer caractere (Letra pura, Letra com acento ou Apóstrofo)
    """
    # 1. Se for apóstrofo direto (conforme seu código React)
    if letra in ["'", "’"]:
        return tabela_acentos.get("'", 0) # Retorna 2 (geralmente)

    # 2. Tenta pegar valor direto (Letra sem acento: A, B, C...)
    valor = tabela_numeros.get(letra, 0)
    
    # 3. Se não achou (é 0), provavelmente é uma letra com acento (Á, Õ, Ç...)
    if valor == 0:
        # Normaliza para separar (Ex: 'Á' vira 'A' + '´')
        normalizado = unicodedata.normalize('NFD', letra)
        if not normalizado: return 0
        
        letra_base = normalizado[0]
        acentos = normalizado[1:]
        
        # Pega valor da base
        valor = tabela_numeros.get(letra_base, 0)
        
        # Soma os acentos
        for acento in acentos:
            valor += tabela_acentos.get(acento, 0)
            
    return valor

def reduzir_numero_mestre(numero):
    """Reduz para 1 dígito, mas PRESERVA 11 e 22"""
    while numero >= 10 and numero not in [11, 22]:
        soma = sum(int(digito) for digito in str(numero))
        numero = soma
    return numero

def calcular_expressao(nome):
    """Soma TUDO e reduz (mantendo 11/22)"""
    if not nome:
        return ""

    # Normaliza apóstrofo e põe em maiúsculo
    nome_tratado = nome.upper().replace("’", "'").strip()
    
    soma_total = 0
    
    for caractere in nome_tratado:
        # Ignora espaços
        if caractere == ' ':
            continue
            
        soma_total += calcular_valor_unificado(caractere)

    return reduzir_numero_mestre(soma_total)