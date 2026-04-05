# import numpy as np

# A = np.array([[3, 1],
#               [2, 0]])
# B = np.array([[2, 1],
#               [1, -1]])
# C = np.array([[-1, 1, 2], 
#               [2, 0, -1]])

# result_axb = np.matmul(A, B);
# result_bc = np.dot(B, C)

# print(f'Hasil A x B = \n{result_axb}')
# print(f'Hasil B . C = \n{result_bc}')

# nomor 2
# import math

# fact_6 = math.factorial(6)
# print(f'Hasil 6! = {fact_6}')

# distribution_fact = math.factorial(8) / math.factorial(5)
# print(f'Hasil 8! / 5! = {distribution_fact}')

# nomor 3
import numpy as np

vec_A = np.array([5, 3, 7]);
vec_B = np.array([12, -3, 1])

len_vec_A = np.linalg.norm(vec_A)
len_vec_B = np.linalg.norm(vec_B)

dot_product = np.dot(vec_A, vec_B)

cross_product = np.cross(vec_A, vec_B)

print(f'Panjang vektor A = {len_vec_A}')
print(f'Panjang vektor B = {len_vec_B}')
print(f'Dot product A . B = {dot_product}')
print(f'Cross product A x B = {cross_product}')