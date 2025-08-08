# -*- coding: utf-8 -*-
"""
Created on Fri Sep 30 17:52:16 2022

@author: user
"""
from pwn import *
import base64

r = remote('edu-ctf.zoolab.org',10101)

ct = r.readline()[:-1].decode()

ct = bytes.fromhex(ct)
pt= b""


assert len(ct) % 16 == 0##len = 64
nblock = len(ct) // 16
for block in range(1,nblock):
    block_pt = b""
    block_ct = ct[block*16: (block+1)*16]#這個block(每個block 16個)
    last_ct = ct[(block-1)*16 :block*16]#上一個block
    for idx in range(15,-1,-1):#從last_ct裡的16bit的最後一個bit開始 
        postfix = bytes([i ^ j for i, j in zip(block_pt , last_ct[idx +1:])])
        #POST是已知後墜的明文在哪裡 把已知的明文跟原本的密文做XOR 就會是0(把解密完的翻成0) 做歸零 
        #(原本拿密文去會是明文 那把他跟明文XOR就會是0)
        #爆破方法:把後面的變成0 去翻我現在想猜的byte 把她翻成0X80就會是隊的 (^ 按位異或運算符：當兩對應的二進位相異時，結果為1)
        prefix = last_ct[:idx]#前面未知的密文
        #print(block_pt , last_ct[idx +1:])
        #print("hhh:",postfix)D
        for  i in range(128,256):#因為ascii範圍0~127 固定會翻最高BIT 只有padding翻成0x80會說正確 
        #如果所有嘗試padding全錯 代表那格是0x80才會被翻成比128小的那128種(只有ox80最高的bit是1其他是0)
            now = prefix +bytes([i ^ last_ct[idx]]) +postfix + block_ct
            #組成現在嘗試爆破的last_ct (IV)+  block_ct 組合並上傳測試 Well received即能找到 block_pt
            r.sendline(now.hex().encode("ascii"))
            res = r.readline()
            if res == b"Well received :)\n":
                #print(len(now))
                block_pt = bytes([i^ 0x80]) +block_pt
                break
        else:
            block_pt = bytes([0x80]) + block_pt
            
    pt += block_pt
    print(pt)
print(pt)#明文