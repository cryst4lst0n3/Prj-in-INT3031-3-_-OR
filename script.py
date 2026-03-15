import sys

def read_input():
    # Đọc n (kích thước ma trận) và m (số phần tử khác 0)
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

def bf(n, m, elements):
    # Hàm này không đổi, dùng list vẫn chạy bình thường
    opt = 0
    res = 0
    for i in range(0, 2**n):
        tmp = 0
        for j in range(0, m):
            x1 = elements[j][0]
            x2 = elements[j][1]
            x3 = elements[j][2]

            y1 = (i >> x1) & 0x1
            y2 = (i >> x2) & 0x1
            tmp += y1 * y2 * x3
        if tmp > opt:
            opt = tmp
            res = i 
    return res

def benefit(arr, mask):
    m = len(arr)
    f = 0
    for i in range(0,m):
            x1 = (mask >> arr[i][0]) & 0x1
            x2 = (mask >> arr[i][1]) & 0x1
            if x1 and x2:
                f += arr[i][2]  
    return f

def greedy(n, m, arr):
    mask = 0
    func = 0
    for i in range(0, n):
        k = benefit(arr,mask | (1 << i))
        if k > func:
            mask |= (0x1 << i)
            func = k
    return mask, func
def solve(n,m,arr):
    mask,f = greedy(n,m,arr)
    terminated = False
    
    while  terminated == False:
        tmp = [mask,f]
        terminated = True
        #print("in here")
        for i in range(0,n):
            msk = mask
            msk ^= (1 << i)
            bnf = benefit(arr,msk)
            if bnf > tmp[1]:
                tmp[1] = bnf
                tmp[0] = msk
                terminated = False
        mask = tmp[0]
        f = tmp[1]
    return mask
                   
# Main logic
input_data = read_input()
if input_data[0] is not None:
    n, m, arr = input_data
    res = solve(n, m, arr)
    
    # In kết quả
    temp_n = n
    while temp_n > 0:
        print(res & 0x1, end=" ")
        res >>= 1
        temp_n -= 1