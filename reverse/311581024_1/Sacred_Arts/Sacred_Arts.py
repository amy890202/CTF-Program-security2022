# -*- coding: utf-8 -*-
"""
Created on Tue Nov  1 16:25:30 2022

@author: user
"""
array_cmp = ['8D909984B8BEB3BAh', '8D9A929E98D1928Bh', 'D0888BD192909CD2h', '8C9DC08F978FD1BDh', 'D9C7C7CCCDCBC292h', 'C8CFC7CEC2BE918Dh', 'FFFFFFFFFFFF82CFh']

s = '' 
for item in array_cmp:
    t=""
    for i in range(len(item)//2):
        if i == len(item)//2-1:
            t =  t + chr(int(int(item[2*i:2*(i+1)],16)^int('FF',16))+1)
        else:
            t =  t + chr(int(item[2*i:2*(i+1)],16)^int('FF',16))
    s+=t[::-1]
print(s)

