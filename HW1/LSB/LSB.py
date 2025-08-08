# -*- coding: utf-8 -*-
"""
Created on Thu Oct  6 14:00:24 2022

@author: user
"""
from pwn import *
import base64
from decimal import Decimal
import sympy
from Crypto.Util.number import long_to_bytes




def dec_to_bin(dec):#十進位轉3進位
    bin = []
    while dec / 3 > 0:
        bin.append(str(dec % 3))
        dec = dec // 3
    bin.reverse()
    return ''.join(bin)
def bin_to_dec(bin_str):#3進位轉10進位
    bin = [int(n) for n in bin_str ]
    dec = [bin[-i - 1] * pow(3, i) for i in range(len(bin))]
    return int(sum(dec))

r = remote('edu-ctf.zoolab.org',10102)
ct = r.read().decode()
a = ct.split('\n')
n = int(a[0])#(n = p * q)
e = int(a[1])#65537
enc = int(a[2])#enc = pow(m, e, n)
print(ct)

sendtest = str(enc)
r.sendline(sendtest.encode('ascii'))
x0 = int(r.read().decode())
print(x0)


inv = sympy.mod_inverse(3, n)
tt = pow(inv,e,n)#e=65537
x_list=[x0]
tmpp= 0
for i in range(1,3000):
    #send = str(pow(inv**i,e)*enc)
    send = str(pow(tt,i,n)*enc)
    r.sendline(send.encode('ascii'))
    rr = int(r.read().decode())
    lenx = i#len(x_list)

    tmp = inv * tmpp +  inv*x_list[i-1]
    tmpp = tmp
    x = (rr - (tmp)%n)%3
    print(x)
    x_list.append(x)


x_list.reverse()  
print(bin_to_dec(x_list))
print(long_to_bytes(bin_to_dec(x_list)))

