import random

def generate_testcase(n_max, m_ratio, val_range, filename):
    n = n_max
    # Tạo danh sách các phần tử khác 0 (đảm bảo đối xứng)
    matrix_elements = {}
    
    # Ưu tiên tạo các phần tử đường chéo q_ii để đảm bảo f(x) dương 
    for i in range(n):
        val = random.randint(1, val_range) # q_ii dương để dễ đạt f(x) > 0
        matrix_elements[(i, i)] = val
        
    # Tạo các phần tử q_ij ngẫu nhiên
    possible_pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    num_pairs = int(len(possible_pairs) * m_ratio)
    selected_pairs = random.sample(possible_pairs, min(num_pairs, len(possible_pairs)))
    
    for i, j in selected_pairs:
        val = random.randint(-val_range, val_range)
        if val != 0:
            matrix_elements[(i, j)] = val
            matrix_elements[(j, i)] = val # Đảm bảo đối xứng 

    m = len(matrix_elements)
    
    with open(filename, 'w') as f:
        f.write(f"{n} {m}\n")
        for (i, j), val in matrix_elements.items():
            f.write(f"{i} {j} {val}\n")

# Sinh một số testcase mẫu
generate_testcase(10, 0.5, 100, "test_small.inp")   # Test nhỏ
generate_testcase(400, 0.1, 10**9, "test_super.inp") # Test tối đa [cite: 11, 12]