"""Create simple solid-background PNG icons without third-party packages."""
from __future__ import annotations
import struct,zlib
from pathlib import Path

def png(size):
    rows=[]
    for y in range(size):
        row=bytearray([0])
        for x in range(size):
            border=size//5<x<size*4//5 and size//5<y<size*3//5
            stand=size*9//20<x<size*11//20 and size*3//5<y<size*4//5
            color=(126,229,188) if border or stand else (18,49,40)
            row.extend((*color,255))
        rows.append(bytes(row))
    chunk=lambda kind,data:struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',size,size,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(rows)))+chunk(b'IEND',b'')

for n in (192,512):
    (Path(__file__).resolve().parents[1]/'template'/'icons'/f'icon-{n}.png').write_bytes(png(n))
