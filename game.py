import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',filename='results.log', filemode='w')
log = logging.getLogger(__name__)

# Матрица затрат
A = [
    [6, 12, 20, 24],
    [9, 7, 9, 28],
    [23, 18, 15, 19],
    [27, 24, 21, 15]
]
log.info(f"Матрица затрат: {A}")

# Матрица рисков
def R(matrix):
    if not matrix:
        return matrix

    min_values = [min(col) for col in zip(*matrix)]
    R = [[row[j] - min_values[j] for j in range(len(row))] for row in matrix]
    log.info(f"Матрица рисков: {R}")
    return R

# Критерий Вальда и Сэвиджа
def Valda(matrix):
    if not matrix:
        return matrix

    max_values = [max(row) for row in matrix]
    V = min(max_values)
    index = max_values.index(V)
    return index + 1

# Критерий Гурвица
def Gurvic(matrix, p):
    if not matrix:
        return matrix
    G = [p*min(matrix[0]) + (1 - p)*max(matrix[0]), p*min(matrix[1]) + (1 - p)*max(matrix[1]), p*min(matrix[2]) + (1 - p)*max(matrix[2]), p*min(matrix[3]) + (1 - p)*max(matrix[3])]
    min_values = min(G)
    index = G.index(min_values)
    return index + 1

p = 0.5
R = R(A)
print("Критерий Вальда:", Valda(A))
print("Критерий Сэвиджа:", Valda(R))
print("Критерий Гурвица А:", Gurvic(A, p))
print("Критерий Гурвица R:", Gurvic(R, p))

log.info("РЕЗУЛЬТАТЫ РАСЧЕТА")
log.info(f"Вальд (затраты): {Valda(A)}")
log.info(f"Сэвидж (риски): {Valda(R)}")
log.info(f"Гурвиц (затраты): {Gurvic(A, p)}")
log.info(f"Гурвиц (риски): {Gurvic(R, p)}")


