import numpy as np
import random

state = random.randint(0, 1 << 64)
txt = [1, 0, 1, 0, 0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 0]

def getbit():
    global state
    state <<= 1
    if state & (1 << 64):
        state ^= 0x1da785fc480000001
        return 1
    return 0
def condense(f_min):   
    f = list(set(f_min))
    for i in f_min:
        if f_min.count(i) % 2 ==0:
            if i in f:
                f.remove(i)
    f = sorted(f, reverse=True)        
    return f

def the_same(l):        
    for i in range(len(l)-1):
        if l[i]!=l[i+1]:        
            return False
    return True
 
def print_f(f_min):
    result = ''     
    for i in f_min: 
        if i == 0: 
            result += '1' 
        else: 
            result += 'x^' + str(i) 
        if i != f_min[-1]: 
            result += '+' 
    return result 
 
def Seq2list(sequence): 
    result = [] 
    for i in sequence: 
        result.append(int(i)) 
    return result 

def Berlekamp_Massey(sequence): 
    f_min = [0] 
    l = [0]     
    for i in range(len(sequence)):
        d = 0           
        for j in f_min:  
            d += sequence[i+j-max(l)] 
        d = d %2            
        if d == 0:     
            l.append(l[i])     
        else:        
            if the_same(l):    
                n = i
                fn = f_min.copy()      
                f_min.append(i+1)
                l.append(i+1)
            else:              
                if max(f_min) > max(fn):
                    m = n 
                    fm = fn.copy()
                n = i
                fn = f_min.copy()
                if m-l[m] >= n-l[n]: 
                    f_min += [j+(m-l[m]-n+l[n]) for j in fm]
                else:
                    f_min = [j+(-m+l[m]+n-l[n]) for j in f_min] + fm
                l.append(max(f_min))     
    f_min = condense(f_min)                
    return f_min


    
t = []
for _ in range(128):
    for _ in range(36):
        getbit()
    t.append(getbit())
print(Berlekamp_Massey(t))

