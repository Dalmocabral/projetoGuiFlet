import unicodedata
from calculo.tabelaNumerologica import tabela_numeros, tabela_acentos, sequencia_negativa

def reduzir_piramide(n):
    """Reduz para 1 a 9."""
    while n > 9:
        n = sum(int(d) for d in str(n))
    return n

def calcular_valor_letra(letra):
    """Calcula valor da letra para a pirâmide."""
    if not letra.strip(): return 0
    if letra in tabela_acentos: return tabela_acentos[letra]

    normalizado = unicodedata.normalize('NFD', letra)
    letra_base = normalizado[0]
    acentos = normalizado[1:]
    valor = tabela_numeros.get(letra_base, 0)
    for acento in acentos:
        valor += tabela_acentos.get(acento, 0)
    return valor

def gerar_piramide(nome):
    """Gera a estrutura numérica da pirâmide."""
    if not nome: return []

    nome_limpo = nome.upper().replace(" ", "")
    letras = list(nome_limpo)
    numeros = [calcular_valor_letra(l) for l in letras]
    
    piramide = []
    piramide.append({'tipo': 'letras', 'dados': letras})
    piramide.append({'tipo': 'numeros', 'dados': numeros})
    
    linha_atual = numeros
    while len(linha_atual) > 1:
        nova_linha = []
        for i in range(len(linha_atual) - 1):
            soma = linha_atual[i] + linha_atual[i+1]
            nova_linha.append(reduzir_piramide(soma))
        piramide.append({'tipo': 'numeros', 'dados': nova_linha})
        linha_atual = nova_linha
        
    return piramide

def encontrar_sequencias(piramide_dados):
    """
    CORREÇÃO LÓGICA:
    Usa contagem sequencial para garantir que grupos de 4 números (ex: 7777)
    marquem apenas os primeiros 3 (777), exatamente como no React.
    """
    destaques = set()
    interpretacoes = {}
    
    for r_idx, linha in enumerate(piramide_dados):
        if linha['tipo'] == 'letras': continue
        
        dados = linha['dados']
        if len(dados) < 3: continue
        
        current_num = None
        count = 0
        
        # Percorre a linha contando repetições
        for i, num in enumerate(dados):
            if num == current_num:
                count += 1
                
                # Se chegou EXATAMENTE a 3, marca a sequência
                if count == 3:
                    # Adiciona coordenadas ao set de destaques
                    destaques.add(f"{r_idx}_{i-2}")
                    destaques.add(f"{r_idx}_{i-1}")
                    destaques.add(f"{r_idx}_{i}")
                    
                    # Salva a interpretação
                    key = f"{num}{num}{num}"
                    if key in sequencia_negativa:
                        interpretacoes[key] = sequencia_negativa[key]
                
                # Se count > 3, não fazemos nada (ignora o 4º digito)
                
            else:
                # Reinicia a contagem para o novo número
                current_num = num
                count = 1
    
    return destaques, interpretacoes

def obter_arcano_piramide(dados_piramide):
    """
    Retorna o último número (ponta) da pirâmide invertida.
    """
    if not dados_piramide:
        return ""
    
    # A última linha da lista é a ponta da pirâmide
    ultima_linha = dados_piramide[-1]
    
    # Verifica se tem dados e retorna o primeiro (e único) elemento
    if ultima_linha and 'dados' in ultima_linha and len(ultima_linha['dados']) > 0:
        return str(ultima_linha['dados'][0])
    
    return ""