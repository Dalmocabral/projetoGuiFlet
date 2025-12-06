# Arquivo: calculo/dividas.py

def calcular_dividas_carmicas(data_nascimento, expressao, destino, motivacao):
    """
    Verifica Dívidas Cármicas (13, 14, 16, 19) no dia de nascimento
    e nos números principais.
    """
    dividas = set() # Set para evitar duplicatas (ex: ter 13 duas vezes)

    # 1. Verifica o Dia de Nascimento
    # No Flet estamos usando formato DD/MM/AAAA
    if data_nascimento and "/" in data_nascimento:
        try:
            # Pega a primeira parte (Dia)
            dia = int(data_nascimento.split('/')[0])
            
            if dia in [13, 14, 16, 19]:
                dividas.add(dia)
        except ValueError:
            pass # Se a data estiver incompleta ou errada, ignora

    # 2. Verifica nos Números Principais
    # Mapeamento conforme sua lógica React:
    # 4 -> 13, 5 -> 14, 7 -> 16, 1 -> 19
    map_dividas = {
        4: 13,
        5: 14,
        7: 16,
        1: 19
    }

    # Lista dos números calculados
    numeros_principais = [expressao, destino, motivacao]

    for numero in numeros_principais:
        # Garante que é número inteiro para comparar
        try:
            num_int = int(numero)
            if num_int in map_dividas:
                dividas.add(map_dividas[num_int])
        except (ValueError, TypeError):
            continue

    # 3. Formata o retorno
    if not dividas:
        return "Nenhuma"

    # Ordena (13, 14...) e transforma em string "13, 14"
    lista_ordenada = sorted(list(dividas))
    return ", ".join(str(d) for d in lista_ordenada)