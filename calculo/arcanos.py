from datetime import date, timedelta
import unicodedata
from calculo.tabelaNumerologica import tabela_numeros, tabela_acentos

def reduzir_estrito(n):
    """Reduz para 1 a 9."""
    while n > 9:
        n = sum(int(d) for d in str(n))
    return n

def get_valor_letra(letra):
    """Calcula valor da letra com acento."""
    if not letra: return 0
    l = letra.upper()
    
    # Verifica acentos isolados
    if l in tabela_acentos:
        return tabela_acentos[l]

    normalizado = unicodedata.normalize('NFD', l)
    base = normalizado[0]
    acentos = normalizado[1:]
    
    val = tabela_numeros.get(base, 0)
    for a in acentos:
        val += tabela_acentos.get(a, 0)
    return val

def calcular_arcanos_transito(nome, data_nascimento):
    """
    Gera a lista de Arcanos de Trânsito (Ciclos de 4 anos).
    """
    if not nome or not data_nascimento:
        return []

    try:
        # Extrai dia da data (DD/MM/AAAA)
        partes = data_nascimento.split('/')
        if len(partes) != 3: return []
        
        dia_nasc = int(partes[0])
        mes_nasc = int(partes[1])
        ano_nasc = int(partes[2])

        # Limpa nome
        nome_limpo = nome.replace(" ", "").upper()
        letras = list(nome_limpo)

        # LINHA VERMELHA: Valor da Letra + Dia Nascimento (Reduzido)
        linha_vermelha = []
        for letra in letras:
            val = get_valor_letra(letra)
            linha_vermelha.append(reduzir_estrito(val + dia_nasc))

        # ARCANOS: Junção dos números vizinhos
        arcanos_list = []
        for i in range(len(linha_vermelha) - 1):
            num1 = linha_vermelha[i]
            num2 = linha_vermelha[i+1]
            arcanos_list.append(int(f"{num1}{num2}"))

        # GERAÇÃO DOS PERÍODOS
        duracao_anos = 4
        
        # Data inicial (Nascimento)
        data_atual = date(ano_nasc, mes_nasc, dia_nasc)
        idade_atual = 0
        
        hoje = date.today()
        resultado = []

        for arcano in arcanos_list:
            inicio_data = data_atual
            inicio_idade = idade_atual
            
            # Avança 4 anos
            try:
                # Tenta criar data 4 anos na frente (cuidado com 29 fev)
                nova_data = data_atual.replace(year=data_atual.year + duracao_anos)
            except ValueError:
                # Caso seja 29/02 e caia num ano não bissexto
                nova_data = data_atual.replace(year=data_atual.year + duracao_anos, day=28)
            
            data_atual = nova_data
            idade_atual += duracao_anos
            
            # O fim é um dia antes do próximo aniversário de ciclo
            fim_comparacao = data_atual - timedelta(days=1)
            
            # Verifica se é o período atual
            is_atual = inicio_data <= hoje <= fim_comparacao
            
            resultado.append({
                "arcano": arcano,
                "inicio": inicio_data.strftime("%d/%m/%Y"),
                "fim": fim_comparacao.strftime("%d/%m/%Y"),
                "idade_txt": f"{inicio_idade} - {idade_atual} anos",
                "is_atual": is_atual
            })

        return resultado

    except (ValueError, IndexError):
        return []