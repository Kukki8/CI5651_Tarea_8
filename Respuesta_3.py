import collections
def costo(W, DP_lookup, j, x):
    return W[j] * x + DP_lookup[j]

def esRedundante(W, DP_lookup, i, j, k):
    m_i, m_j, m_k = W[i], W[j], W[k]
    b_i, b_j, b_k = DP_lookup[i], DP_lookup[j], DP_lookup[k]
    
    return (b_j - b_i) * (m_j - m_k) >= (b_k - b_j) * (m_i - m_j)

class CorrectedMonotonicCHT:
    def __init__(self):
        self.deque = collections.deque()

    def agregarLinea(self, W, DP_lookup, indiceLinea):
        while len(self.deque) >= 2:
            j = self.deque[-1]
            iPrevio = self.deque[-2]
            k = indiceLinea

            if esRedundante(W, DP_lookup, iPrevio, j, k):
                self.deque.pop()
            else:
                break
        
        self.deque.append(indiceLinea)

    def query(self, W, DP_lookup, x):
        if not self.deque:
            return float('inf'), -1

        while len(self.deque) >= 2:
            j1 = self.deque[0]
            j2 = self.deque[1]
            
            if costo(W, DP_lookup, j1, x) >= costo(W, DP_lookup, j2, x):
                self.deque.popleft()
            else:
                break
                
        jOptimo = self.deque[0]
        return costo(W, DP_lookup, jOptimo, x), jOptimo

def minParticion(rects):

    n = len(rects)

    rects.sort(key=lambda r: (r[0], -r[1]))
    recOrdenados = rects
    n = len(recOrdenados)
    
    H = [r[0] for r in recOrdenados]
    W = [r[1] for r in recOrdenados]
    
    DP = [0] * n
    DP_lookup = [0] * (n + 1) 

    Path = [0] * n 
    
    cht = CorrectedMonotonicCHT()
    
    cht.agregarLinea(W, DP_lookup, 0)

    for i in range(n):
        x_query = H[i]
        cost, jOptimo = cht.query(W, DP_lookup, x_query)
        
        DP[i] = cost
        Path[i] = jOptimo
        
        if i + 1 < n:
            indexNuevaLinea = i + 1
            DP_lookup[indexNuevaLinea] = DP[i]
            cht.agregarLinea(W, DP_lookup, indexNuevaLinea)
        
    particion = []
    i = n - 1
    while i >= 0:
        j = Path[i]
        particion.append([recOrdenados[k] for k in range(j, i + 1)])
        i = j - 1
    particion.reverse()

    return DP[n - 1], particion

R = [(6, 1), (1, 8), (2, 2)]
costo, particiones = minParticion(R)
print("Costo minimo:", costo)
print("Particiones optimas:")
for group in particiones:
    print(group)