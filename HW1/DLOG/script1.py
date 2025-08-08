from factordb.factordb import FactorDB
from Crypto.Util.number import isPrime, bytes_to_long
import math
from Crypto.Util.number import *
from pwn import *
from Crypto.Util.number import long_to_bytes
from sage.all import *

n = getPrime(1024)
b = 1
while(True):
    p = getPrime(1024) -1
    f = FactorDB(p)
    f.connect()
    result = f.get_factor_list()
    result.append(0)
    if (result[1]>0):
        print(p)
        n = p + 1;
        b = result[0]
        break;

nc = remote("edu-ctf.zoolab.org",10103)
r.readuntil(b"give me a prime")
r.sendline(str(p).encode())
r.readuntil(b"give me a number")
r.sendline(str(b).encode())
r.readuntil(b"The hint about my secret:")
ct = int(r.realine().strip())

b = Mod(b,p)
ct = Mod(ct,p)
flag = discrete_log(ct,b)
print(long_to_bytes(flag))
