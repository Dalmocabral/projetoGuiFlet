import unicodedata
# Importando as tabelas que você já criou
from calculo.tabelaNumerologica import tabela_numeros, tabela_acentos, vogais

def mapear_nome(nome_completo):
    """
    Recebe um nome (str) e retorna uma lista de dicionários com:
    letra, valor, is_vogal (para colorir)
    """
    resultado = []
    
    # Normaliza para separar acentos (Ex: 'Á' vira 'A' + '´')
    nome_normalizado = unicodedata.normalize('NFD', nome_completo)
    
    i = 0
    while i < len(nome_normalizado):
        char = nome_normalizado[i].upper()
        valor = 0
        letra_original = char # Para exibir na tela
        
        # Ignora espaços, mas mantemos na lista para dar espaçamento visual
        if char == ' ':
            resultado.append({'letra': ' ', 'valor': None, 'is_vogal': False})
            i += 1
            continue
            
        # 1. Busca valor base na tabela de números
        if char in tabela_numeros:
            valor = tabela_numeros[char]
        
        # 2. Verifica se o PRÓXIMO caractere é um acento
        if i + 1 < len(nome_normalizado):
            prox_char = nome_normalizado[i+1]
            if prox_char in tabela_acentos:
                valor += tabela_acentos[prox_char]
                # Se tinha acento, a letra original visualmente é a junção (opcional, ou mostra sem acento)
                # Para exibir bonito, vamos tentar pegar o char original do texto não normalizado
                # Mas simplificando: vamos pular o indice do acento
                i += 1 

        # Se encontrou um valor válido, adiciona
        if valor > 0:
            # Verifica se é vogal (Baseado na lista que você passou)
            is_vogal = char in vogais
            
            # Ajuste Y e W (podem ser vogais ou consoantes dependendo da regra, 
            # aqui estou seguindo sua lista simples)
            
            resultado.append({
                'letra': char, # Aqui mostra a letra base (ex: A). Se quiser mostrar Á, precisa tratar string original.
                'valor': valor,
                'is_vogal': is_vogal
            })
            
        i += 1
        
    return resultado