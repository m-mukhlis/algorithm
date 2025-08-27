def kalkulator_matrix(menu):
    rows = 3
    cols = 3

    matrix_a = input_matrix(rows, cols, "A")
    matrix_b = input_matrix(rows, cols, "B")
    
    match menu:
        case 1:
            return penjumlahan_matrix(matrix_a, matrix_b)
        case 2:
            return pengurangan_matrix(matrix_a, matrix_b)
        case 3:
            return perkalian_matrix(matrix_a, matrix_b)
        case 4:
            is_a, is_b = is_matrix_satuan(matrix_a, matrix_b)
            return "\n".join([f"Matriks A {"adalah" if is_a else "bukan"} matriks satuan",
                              f"Matriks B {"adalah" if is_b else "bukan"} matriks satuan"])
        case _:
            return "Bukan pilihan yang benar"


def input_matrix(rows, cols, id):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            num = int(input(f"Masukkan elemen ({i+1, j+1}) matrix {id}: "))
            row.append(num)
        matrix.append(row)
    return matrix

def penjumlahan_matrix(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a))] for i in range(len(a[0]))]

def pengurangan_matrix(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a))] for i in range(len(a[0]))]

def perkalian_matrix(a, b):
    result = []
    for i in range(len(a)):
        row = []
        for j in range(len(b[0])):
            total = 0
            for k in range(len(a[0])):
                total += a[i][k] * b[k][j]
            row.append(total)
        result.append(row)
    return result

def is_matrix_satuan(a, b):
    is_a, is_b = True, True
    for row in a:
        for col in row:
            if col != 0 & col != 1:
                is_a = False
                break
    
    for row in b:
        for col in row:
            if col != 0 & col != 1:
                is_b = False
                break
    return is_a, is_b

menu = int(input("Masukkan menu pilihan: "))
print(kalkulator_matrix(menu))



# def input_matrix(rows, cols, id):
#     matrix = [[0 for j in range(cols)] for i in range(rows)]
#     for i in range(rows):
#         for j in range(cols):
#             matrix[i][j] = int(input(f"Masukkan elemen {i+1, j+1} matrix {id}: "))
#     return matrix


# def perkalian_matrix(a, b):
#     result = [[0 for j in range(len(b[0]))] for i in range(len(a))]
#     for i in range(len(a)):
#         for j in range(len(b[0])):
#             for k in range(len(a[0])):
#                 result[i][j] += a[i][k] * b[k][j]
#     return result
