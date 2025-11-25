import numpy as np

def FFTRecursiva(a, inversa):

    n = len(a)
    # Caso Base
    if n == 1:
        return a

    signo = 1 if inversa else -1 
    w = np.exp(signo * 2j * np.pi / n)
    
    # Separamos en pares e impares
    a_par = a[::2]
    a_impar = a[1::2]

    s = FFTRecursiva(a_par, inversa)
    t = FFTRecursiva(a_impar, inversa)

    r = np.zeros(n, dtype=np.complex128)
    for j in range(n // 2):
        factorGiro = w**j 
        
        r[j] = s[j] + factorGiro * t[j]
        r[j + n // 2] = s[j] - factorGiro * t[j]
        
    return r

def maxDecomp(n):

    D = np.zeros(n + 1, dtype=np.int64)
    for i in range(1, n + 1):
        for S in range(i, n + 1, i):
            D[S] += 1
            
    dFunc = D[1:]

    tamRequerido = 2 * n
    tamFft = 1
    while tamFft < tamRequerido:
        tamFft *= 2


    dFuncInicial = np.pad(dFunc, (0, tamFft - n), 'constant')
    fftResult = FFTRecursiva(dFuncInicial, False)
    convolucion = fftResult * fftResult
    numComplejo = FFTRecursiva(convolucion, True) / tamFft
    resultDecomp = np.round(numComplejo.real).astype(np.int64)
    maxValorDecomp = 0
    X_optimo = 0
    
    for i in range(n - 1):
        X = i + 2
        if resultDecomp[i] > maxValorDecomp:
            maxValorDecomp = resultDecomp[i]
            X_optimo = X
            
    return maxValorDecomp, X_optimo


# Ejemplo de prueba 1
n = 6
valMax, x = maxDecomp(n)

print(f"--- Resultado 1 del Algoritmo Decomp(X) ---")
print(f"El máximo valor de decomp(X) para X <= {n} es: {valMax}")
print(f"Se encuentra en X = {x}")

# Ejemplo de prueba 2
n2 = 10
valMax2, x2 = maxDecomp(n2)

print(f"--- Resultado 2 del Algoritmo Decomp(X) ---")
print(f"El máximo valor de decomp(X) para X <= {n2} es: {valMax2}")
print(f"Se encuentra en X = {x2}")