cat > calculadora.py << 'EOF'
# Calculadora simple
# Proyecto: Procesos Informaticos

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: no se puede dividir entre cero"

print("=== CALCULADORA ===")
print("Suma 10 + 5 =", sumar(10, 5))
print("Resta 10 - 5 =", restar(10, 5))
print("Multiplicacion 10 x 5 =", multiplicar(10, 5))
print("Division 10 / 5 =", dividir(10, 5))
EOF