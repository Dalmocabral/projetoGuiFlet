# Arquivo: calculo/cores.py
from calculo.tabelaNumerologica import cores_favoraveis

def calcular_cores_favoraveis(expressao):
    """
    Retorna as cores baseadas no Número de Expressão.
    """
    if not expressao:
        return ""

    try:
        # Garante que é inteiro para buscar no dicionário
        num = int(expressao)
        
        dados = cores_favoraveis.get(num)
        
        if not dados:
            return "Nenhuma informação disponível"
            
        # Junta a lista de cores em uma string: "Vermelho, Laranja"
        return ", ".join(dados['cores'])

    except (ValueError, TypeError):
        return ""