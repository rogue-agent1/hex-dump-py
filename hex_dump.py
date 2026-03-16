#!/usr/bin/env python3
"""Hex dump — display binary data in hex+ASCII format."""
def hexdump(data,width=16):
    if isinstance(data,str):data=data.encode()
    lines=[];offset=0
    while offset<len(data):
        chunk=data[offset:offset+width]
        hex_part=" ".join(f"{b:02x}" for b in chunk)
        ascii_part="".join(chr(b) if 32<=b<127 else "." for b in chunk)
        lines.append(f"{offset:08x}  {hex_part:<{width*3}} |{ascii_part}|")
        offset+=width
    return"\n".join(lines)
def from_hex(hex_str):
    hex_str=hex_str.replace(" ","").replace("\n","")
    return bytes.fromhex(hex_str)
def main():
    print(hexdump("Hello, World! This is a hex dump test."))
if __name__=="__main__":main()
