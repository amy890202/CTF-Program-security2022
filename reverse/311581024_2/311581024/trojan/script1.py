import os 
import base64

    
#0vCh

pic_byte = [0x89,0x50,0x4e,0x47]
data_byte = [0xb9 ,0x26,0x0d,0x2f]


data = []
for i in range(4):
    #data.append(lenpic_byte)
    print(chr(pic_byte[i] ^ data_byte[i]))