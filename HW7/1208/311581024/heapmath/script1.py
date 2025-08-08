from pwn import *
from struct import pack
import sys

context.arch = 'amd64'
context.terminal = ['tmux', 'splitw', '-h']


r = remote('edu-ctf.zoolab.org',10006)


Tcache_subbin10=[]
Tcache_subbin20=[]
Tcache_subbin30=[]
Tcache_subbin40=[]

ans1 = "NULL"
ans2 = "NULL"
e = "NULL"
for i in range(7):
    r.recvuntil('malloc(')
    s = r.recvuntil(');\n')[:-1].decode()
    n = int(s[:-2],16)
    n = n - 0x8 + 0x10
    if n>0x30:
        Tcache_subbin40.append(chr(65+i))
    elif n>0x20:
        Tcache_subbin30.append(chr(65+i))
    elif n>0x10:
        Tcache_subbin20.append(chr(65+i))
for i in range(7):
    r.recvuntil('free(')
    s = (r.recvuntil(');\n')[:-1].decode())[:-2]
    if s in Tcache_subbin40:
        ans2 = s + " --> " + ans2
    elif s in Tcache_subbin30:
        ans1 = s + " --> " + ans1
    elif s in Tcache_subbin20:
        e = s + " --> " + e
r.sendlineafter('?\n> ',ans1)
r.sendlineafter('?\n> ',ans2)



#address:  Y chunk address = X chunk address + X chunk size
Tcache_subbin = [Tcache_subbin10,Tcache_subbin20,Tcache_subbin30,Tcache_subbin40]
s = r.recvline()[:-1].decode()
r.recvuntil('assert( ')
chunk1 = r.recvuntil(' ')[:-1].decode()
r.recvuntil('== ')
s = r.recvuntil(' );\n')[:-4].decode()
chunk2 = r.recvuntil(' ==')[:-3].decode()
print(ord(chunk1))
num = int(s,16)
for i in range(ord(chunk2)-ord(chunk1)):
    for j in range(3):
        if chr(ord(chunk1)+i) in Tcache_subbin[j+1]:
            num += (0x20 + 0x10*j)
s = hex(num)
r.sendlineafter(')\n> ',s)




#index: Bytes//8
r.recvuntil('malloc(')
size = r.recvuntil(')')[:-1].decode()
t = int(size,16) + 16
r.recvuntil('Y[')
s = r.recvuntil(']')[:-1].decode()
num = (int(s) * 8 + t)/8
s = str(num)
r.sendlineafter('\n> ',s)



#tcache fd chall : Y chunk fd = Y chunk address - chunk size 

r.recvuntil('== ')
s = r.recvuntil(' );\n')[:-4].decode()
num = int(s,16)
n = int(size,16) + 16
num = num - n
s = hex(num)
r.sendlineafter(')\n> ',s)

#fastbin fd chall : Y chunk address - chunk size - 0x10 header size 
r.recvuntil('== ')
s = r.recvuntil(' );\n')[:-4].decode()
num = int(s,16)
n = int(size,16) + 16
num = num - n
num = num -16
s = hex(num)
r.sendlineafter(')\n> ',s)




r.recvline()
s = r.recvline()[:-1].decode()
print(s)
r.interactive()