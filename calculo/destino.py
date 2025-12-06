# Arquivo: calculo/destino.py

def calcular_destino(data_nascimento):
    """
    Soma todos os dígitos da data de nascimento.
    Reduz para 1 dígito, mas preserva 11 e 22.
    """
    if not data_nascimento:
        return ""

    # 1. Remove tudo que não é número (remove barras, espaços, letras)
    # Ex: "08/12/1983" vira "08121983"
    numeros_str = "".join(filter(str.isdigit, data_nascimento))
    
    if not numeros_str:
        return ""

    # 2. Soma inicial de todos os dígitos
    soma_total = sum(int(digito) for digito in numeros_str)

    # Função interna de redução (para manter a lógica organizada)
    def reduzir_numero(numero):
        # Verifica se já é mestre logo de cara
        if numero in [11, 22]:
            return numero
            
        while numero >= 10:
            # Soma os dígitos do número atual
            soma = sum(int(digito) for digito in str(numero))
            
            # Verifica se virou mestre durante a redução
            if soma in [11, 22]:
                return soma
                
            numero = soma
            
        return numero

    return reduzir_numero(soma_total)