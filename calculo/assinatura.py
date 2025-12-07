import itertools
from calculo.expressao import calcular_expressao
from calculo.piramide import gerar_piramide, encontrar_sequencias, obter_arcano_piramide

# Arcanos considerados negativos/fatais que não podem aparecer na pirâmide
ARCANOS_NEGATIVOS = [13, 15, 16, 18, 29, 40, 43, 47, 51, 54, 63, 65, 67, 69, 73, 85, 96]

def analisar_assinatura(assinatura, expressao_alvo=None):
    """
    Analisa uma assinatura candidata.
    Retorna um dicionário com todos os dados e flags de aprovação.
    """
    if not assinatura:
        return None

    # Limpeza básica (apenas letras)
    assinatura_limpa = "".join(filter(str.isalpha, assinatura.upper()))
    
    # 1. Gera Pirâmide
    piramide = gerar_piramide(assinatura_limpa)
    
    # 2. Calcula Expressão Atual
    exp_atual = calcular_expressao(assinatura_limpa)
    
    # 3. Verifica Arcanos Negativos (Varrendo todas as linhas numéricas)
    arcanos_encontrados = []
    possui_arcano_negativo = False
    
    for linha in piramide:
        if linha['tipo'] == 'numeros':
            dados = linha['dados']
            # Varre pares vizinhos para formar arcanos (ex: 4 e 7 vira 47)
            for i in range(len(dados) - 1):
                num1 = dados[i]
                num2 = dados[i+1]
                arcano = int(f"{num1}{num2}")
                
                eh_ruim = arcano in ARCANOS_NEGATIVOS
                if eh_ruim:
                    possui_arcano_negativo = True
                
                arcanos_encontrados.append(arcano)

    # 4. Verifica Sequências (333, 555...)
    destaques_seq, _ = encontrar_sequencias(piramide)
    possui_sequencia = len(destaques_seq) > 0
    
    # 5. Validações Finais
    tamanho_valido = 3 <= len(assinatura_limpa) <= 5
    
    expressao_valida = True
    if expressao_alvo:
        try:
            expressao_valida = (int(exp_atual) == int(expressao_alvo))
        except:
            expressao_valida = False
        
    aprovada = (tamanho_valido and 
                expressao_valida and 
                not possui_arcano_negativo and 
                not possui_sequencia)

    return {
        "assinatura": assinatura_limpa,
        "expressao_atual": exp_atual,
        "expressao_alvo": expressao_alvo,
        "piramide": piramide,
        "destaques": destaques_seq, # Para pintar de vermelho na visualização
        "arcano_regente": obter_arcano_piramide(piramide),
        "check": {
            "tamanho": tamanho_valido,
            "expressao": expressao_valida,
            "sem_arcanos": not possui_arcano_negativo,
            "sem_sequencias": not possui_sequencia
        },
        "aprovada": aprovada
    }

def gerar_assinaturas_automaticas(nome_social, expressao_alvo):
    """
    Gera sugestões de assinaturas (3 a 5 letras) baseadas nas letras do nome social.
    """
    if not nome_social or not expressao_alvo:
        return []
        
    # Extrai letras únicas do nome para usar como base de permutação
    # Ex: "DALMO" -> ['D', 'A', 'L', 'M', 'O']
    letras_base = list(set(filter(str.isalpha, nome_social.upper())))
    
    sugestoes = []
    tentados = set()
    max_resultados = 5 
    
    # Tenta combinações de 3, 4 e 5 letras
    for r in range(3, 6):
        if len(sugestoes) >= max_resultados: break
        
        # Gera permutações das letras disponíveis
        combos = itertools.permutations(letras_base, r)
        
        for combo in combos:
            sigla = "".join(combo)
            if sigla in tentados: continue
            tentados.add(sigla)
            
            analise = analisar_assinatura(sigla, expressao_alvo)
            
            if analise and analise['aprovada']:
                sugestoes.append(analise)
                if len(sugestoes) >= max_resultados: break
        
    return sugestoes