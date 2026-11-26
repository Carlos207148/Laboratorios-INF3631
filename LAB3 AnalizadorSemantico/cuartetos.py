

def infijo_a_cuartetos(expresion):
    pd= {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    ad = {'^'}
    operandos, ops, cuartetos = [],[],[]
    temp = 1
    def emitir(op):
        nonlocal temp
        b, a = operandos.pop(), operandos.pop()
        t = f"t{temp}"
        temp = temp + 1
        cuartetos.append(op, a, b, t)
        operandos.append(t)
    # Remover espacios en blanco para procesar caracteres limpios
    tokens = expresion.replace(" ", "")
    for token in tokens:
        # Caso 1: El token es un operando (Letra o Número)
        if token.isalnum():
            operandos.append(token)
        # Caso 2: Paréntesis de apertura
        elif token == '(':
            ops.append(token)
        # Caso 3: Paréntesis de cierre
        elif token == ')':
            while ops and ops[-1] != '(':
                emitir(ops.pop())
            ops.pop() # Eliminar el '(' residual
        # Caso 4: El token es un operador
        elif token in pd:
            while (ops and ops[-1] != '(' and (pd[ops[-1]] >= pd[token]) and token not in ad):
                emitir(ops.pop())
            ops.append(token)
        # Vaciar los elementos restantes de la pila
    while ops:
        emitir(ops.pop())
    return cuartetos

# Pruebas de ejecución
EJEMPLO = "A + B * C ^ D - E"
RESULTADO = infijo_a_cuartetos(EJEMPLO)
for i, c in enumerate(infijo_a_cuartetos(EJEMPLO)):
    print(f"{i}: {c}")
