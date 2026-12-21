# -*- coding: utf-8 -*-
"""HWPX에서 줄 배치 캐시(hp:linesegarray)를 제거한다. 본문·서식은 건드리지 않는다.
캐시가 실제 줄 수와 다르면 한글이 문단 전체를 한 줄에 겹쳐 그린다. 캐시가 없으면 열 때 새로 계산한다.
실행: python strip_lineseg.py <파일.hwpx | hwpx가 든 파일.zip> ...
"""
import io, pathlib, re, sys, zipfile
from xml.etree import ElementTree as ET

PAT = re.compile(rb"<hp:linesegarray>.*?</hp:linesegarray>|<hp:linesegarray\s*/>", re.S)

def strip(data):
    """(새 바이트, 제거 개수). zip 안의 hwpx도 처리한다."""
    out, n = io.BytesIO(), 0
    with zipfile.ZipFile(io.BytesIO(data)) as zi, zipfile.ZipFile(out, "w") as zo:
        for it in zi.infolist():
            b = zi.read(it)
            if it.filename.lower().endswith(".hwpx"):
                b, k = strip(b); n += k
            elif re.fullmatch(r"Contents/section\d+\.xml", it.filename):
                b, k = PAT.subn(b"", b); n += k
                ET.fromstring(b)  # 정형성 검사
            zo.writestr(it, b, compress_type=it.compress_type)
    return out.getvalue(), n

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for a in sys.argv[1:]:
        p = pathlib.Path(a)
        new, n = strip(p.read_bytes())
        if n: p.write_bytes(new)
        print(f"{n:5d}  {p}")
