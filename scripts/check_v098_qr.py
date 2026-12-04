#!/usr/bin/env python3
"""Decode candidate PNGs and reconstruct exact payload (requires Pillow/zxing-cpp)."""
from pathlib import Path
import json,zlib,zipfile,io,hashlib
from PIL import Image
import zxingcpp

BASE=Path(__file__).resolve().parent.parent
D=BASE/'docs/releases/v098'
m=json.loads((BASE/'release_manifest_v098.json').read_text(encoding='utf-8'))
count=m['offline_qr_count'];chunks=[]
for index in range(count):
    p=BASE/'docs/qr/offline/v098'/f'QR_{index+1:02d}_von_{count}.png'
    result=zxingcpp.read_barcode(Image.open(p))
    assert result,p
    b=result.bytes
    assert b[:7]==b'phyphox' and b[7:11].hex()==m['offline_payload_crc32']
    assert b[11]==index and b[12]==count and 0<len(b[13:])<=1328
    chunks.append(b[13:])
payload=b''.join(chunks)
assert payload==(D/'Voyager2_v098_DE_offline.phyphox.zip').read_bytes()
assert f'{zlib.crc32(payload):08x}'==m['offline_payload_crc32']
assert hashlib.sha256(payload).hexdigest()==m['offline_payload_sha256']
with zipfile.ZipFile(io.BytesIO(payload)) as z:
    assert z.read('Voyager2_v098_DE.phyphox')==(BASE/'docs/experiments/Voyager2_v098_DE.phyphox').read_bytes()
assert zxingcpp.read_barcode(Image.open(BASE/'docs/qr/online_v098.png')).text==m['online_qr_url']
print(f'PASS: all {count} offline PNGs decoded; header, index/count, CRC32, SHA256, exact reconstructed experiment; online URL decoded. Android temporary-URL import author-confirmed; permanent Pages URL/scan pending.')
