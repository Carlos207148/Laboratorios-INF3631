

def infijo_a_postfijo(expresion):
    pd= {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    ad = {'^'}
    pila = [] # Almacena operadores y paréntesis
    salida = [] # Resultado en notación postfijo
    # Remover espacios en blanco para procesar caracteres limpios
    tokens = expresion.replace(" ", "")
    for token in tokens:
        # Caso 1: El token es un operando (Letra o Número)
        if token.isalnum():
            salida.append(token)
        # Caso 2: Paréntesis de apertura
        elif token == '(':
            pila.append(token)
        # Caso 3: Paréntesis de cierre
        elif token == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
            if pila and pila[-1] == '(':
                pila.pop() # Eliminar el '(' residual
        # Caso 4: El token es un operador
        elif token in pd:
            while (pila and pila[-1] != '(' and (pd[pila[-1]] >= pd[token]) and token not in ad):
                salida.append(pila.pop())
            pila.append(token)
        # Vaciar los elementos restantes de la pila
    while pila:
        salida.append(pila.pop())
    return "".join(salida)

# Pruebas de ejecución
EJEMPLO = "A + B * C ^ D - E"
RESULTADO = infijo_a_postfijo(EJEMPLO)
print(f"Infijo: {EJEMPLO} -> Postfijo: {RESULTADO}")
