import sys
import random

def read_input():
    try:
        line1 = sys.stdin.readline().split()
        if not line1:
            return None, None, []
        n, m = map(int, line1)
        matrix_elements = []
        for _ in range(m):
            line = sys.stdin.readline().split()
            if line:
                i, j, q_ij = map(int, line)
                matrix_elements.append([i, j, q_ij]) 
        return n, m, matrix_elements
    except ValueError:
        return None, None, []

# Tạo danh sách kề để tối ưu việc truy vấn các phần tử q_ij liên quan đến i
def precompute_adj(n, arr):
    adj = [[] for _ in range(n)]
    for i, j, q in arr:
        if i == j:
            # Lưu phần tử đường chéo (q_ii)
            adj[i].append((i, q))
        else:
            # Lưu q_ij và q_ji. Vì f(x) = sum(q_ij * xi * xj), 
            # khi thay đổi xi, ta cần xét tất cả j sao cho q_ij hoặc q_ji != 0
            adj[i].append((j, q))
            adj[j].append((i, q))
    return adj

# Hàm tính độ lệch (delta) khi đảo ngược bit thứ k trong mask
def get_delta(k, mask, adj):
    delta = 0
    is_k_selected = (mask >> k) & 1
    
    for neighbor, weight in adj[k]:
        if neighbor == k:
            delta += weight
        else:
            # Nếu học sinh 'neighbor' đang được chọn, việc thay đổi 'k' sẽ ảnh hưởng trọng số này
            if (mask >> neighbor) & 1:
                delta += weight
    
    # Nếu đang từ 0 -> 1 thì cộng delta, nếu từ 1 -> 0 thì trừ delta
    return delta if not is_k_selected else -delta

def greedy(n, adj):
    mask = 0
    func = 0
    for i in range(n):
        # Tính delta khi chuyển bit i từ 0 thành 1
        d = get_delta(i, mask, adj)
        if func + d > func:
            mask |= (1 << i)
            func += d
    return mask, func

def solve(n, m, arr, num_restarts=30):
    adj = precompute_adj(n, arr)
    
    global_best_mask = 0
    global_best_f = -float('inf')
    
    for restart in range(num_restarts):
        if restart == 0:
            # Lần 1: Giữ nguyên cấu hình ban đầu bằng thuật toán greedy
            mask, f = greedy(n, adj)
        else:
            # Các lần sau: Khởi tạo cấu hình ngẫu nhiên
            mask = 0
            f = 0
            for i in range(n):
                # Random 50% cơ hội chọn học sinh i
                if random.random() < 0.5:
                    d = get_delta(i, mask, adj)
                    mask |= (1 << i)
                    f += d
                    
        terminated = False
        
        # Leo đồi (Hill Climbing) cho cấu hình hiện tại
        while not terminated:
            best_delta = 0
            best_idx = -1
            terminated = True
            
            for i in range(n):
                d = get_delta(i, mask, adj)
                if d > best_delta:
                    best_delta = d
                    best_idx = i
                    terminated = False
            
            if not terminated:
                f += best_delta
                mask ^= (1 << best_idx)
                
        # Cập nhật kết quả tốt nhất trên toàn cục
        if f > global_best_f:
            global_best_f = f
            global_best_mask = mask
            
    return global_best_mask

# Main logic
if __name__ == '__main__':
    input_data = read_input()
    if input_data[0] is not None:
        n, m, arr = input_data
        
        # Chạy thuật toán với số lần lặp mặc định (có thể tinh chỉnh num_restarts)
        res = solve(n, m, arr, num_restarts=30)
        
        # In kết quả
        output = []
        for i in range(n):
            output.append(str((res >> i) & 1))
        print(" ".join(output))