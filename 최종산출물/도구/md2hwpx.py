# -*- coding: utf-8 -*-
"""마크다운(방법3 문서) → HWPX. 기존 결정기준.hwpx의 header.xml(스타일)을 틀로 쓰고 section0.xml만 생성한다.
줄 배치 캐시(hp:linesegarray)는 쓰지 않는다. 줄 수가 실제와 다르면 한글이 문단 전체를 한 줄에 겹쳐 그리므로, 열 때 한글이 계산하게 둔다."""
import re, sys, zipfile, pathlib, html, io
from xml.etree import ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE = HERE.parent.parent / "AI-Ready_방법1_제안자선언형" / "4_보고서용" / "스키마와_참조구현_결정기준.hwpx"
_Z = zipfile.ZipFile(TEMPLATE)
class _RefFile:
    def __init__(self, rel): self.rel = rel
    def read_bytes(self): return _Z.read(self.rel)
    def read_text(self, encoding="utf-8"): return _Z.read(self.rel).decode(encoding)
class _Ref:
    def __truediv__(self, rel): return _RefFile(rel)
REF = _Ref()
SEC_HEAD = (REF / "Contents/section0.xml").read_text(encoding="utf-8")
SEC_NS = SEC_HEAD[:SEC_HEAD.index("<hp:p ")]                   # <?xml …><hs:sec …>
FIRST_P = SEC_HEAD[SEC_HEAD.index("<hp:p "):SEC_HEAD.index("</hp:p>") + 7]
SECPR_RUN = FIRST_P[FIRST_P.index("<hp:run charPrIDRef=\"1\"><hp:secPr"):FIRST_P.index("</hp:run>") + 9]

WIDTH = 49860
# charPr: 제목 32, h1 33, h2 38, h3 34(bold), 본문 1, 굵게 34, 인용 31, 인용굵게 34, 코드 39, 표머리 35(흰), 표본문 37, 표굵게 36, 표코드 39
C = dict(title=32, h1=33, h2=38, h3=34, body=1, bold=34, quote=31, qbold=34, code=39, th=35, td=37, tdb=36, small=15)
# paraPr: 본문 36(양쪽), 제목 38, 소제목 41, 인용 44, 목록 45, 코드 37, 표머리 39, 표본문 40, 표 컨테이너 23, 센터 35
P = dict(body=36, h=38, h3=41, quote=44, list=45, code=37, th=39, td=40, tbl=23, center=35)

VER = {"1": "V.2", "2": "V.1", "3": "V.2.1"}
def rename(s):
    s = re.sub(r"(?<![_\w])(?:AI-Ready (?:표준화 )?)?방법 ?([123])(?![\d_])", lambda m: f"AI Ready Data {VER[m.group(1)]}", s)
    s = s.replace("제안자 선언형 정합본", "제안자 선언형").replace(" (정합본)", "").replace("(정합본)", "")
    s = s.replace("정합본이다", "판이다").replace("정합본으로", "판으로").replace("정합본", "판")
    s = re.sub(r"V\.2(?!\.)과", "V.2와", s); s = re.sub(r"V\.2(?!\.)은", "V.2는", s); s = re.sub(r"V\.2(?!\.)을", "V.2를", s)
    return s

def esc(t): return html.escape(t, quote=False)

_tid = [1000]
def tid():
    _tid[0] += 1; return str(_tid[0])

# ── 인라인: **굵게**, `코드`, [텍스트](링크), *기울임*(무시)
def runs(text, base, bold, code):
    out = []
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    for part in re.split(r"(\*\*.+?\*\*|`[^`]+`)", text):
        if not part: continue
        if part.startswith("**") and part.endswith("**"): out.append((part[2:-2], bold))
        elif part.startswith("`") and part.endswith("`"): out.append((part[1:-1], code))
        else: out.append((part.replace("**", ""), base))
    return out

def p_xml(run_list, para, charsize=1815, first=None):
    rs = "".join(f'<hp:run charPrIDRef="{c}"><hp:t>{esc(t)}</hp:t></hp:run>' for t, c in run_list if t) or '<hp:run charPrIDRef="1"/>'
    pre = first or ""
    return (f'<hp:p id="0" paraPrIDRef="{para}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">{pre}{rs}'
            f'</hp:p>')

def cell_paras(text, header):
    paras = []
    for line in re.split(r"<br\s*/?>", text):
        line = line.strip()
        if header: paras.append(p_xml(runs(line, C["th"], C["th"], C["th"]), P["th"]))
        else: paras.append(p_xml(runs(line, C["td"], C["tdb"], C["code"]), P["td"], 1643))
    return "".join(paras) or p_xml([], P["td"], 1643)

def table_xml(rows):
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    # 열 너비: 열별 최대 글자 수에 비례(최소 7%, 최대 55%)
    lens = [max(len(re.sub(r"<br\s*/?>|\*\*|`", "", r[i])) for r in rows) for i in range(ncol)]
    lens = [max(l, 2) for l in lens]
    w = [min(max(l / sum(lens), 0.07), 0.55) for l in lens]
    w = [x / sum(w) for x in w]
    widths = [int(WIDTH * x) for x in w]; widths[-1] = WIDTH - sum(widths[:-1])
    trs = []
    for ri, row in enumerate(rows):
        tcs = []
        for ci, cell in enumerate(row):
            bf = 7 if ri == 0 else 6
            tcs.append(f'<hp:tc name="" header="{1 if ri == 0 else 0}" hasMargin="0" protect="0" editable="0" dirty="0" borderFillIDRef="{bf}">'
                       f'<hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="TOP" linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">'
                       f'{cell_paras(cell, ri == 0)}</hp:subList><hp:cellAddr colAddr="{ci}" rowAddr="{ri}"/><hp:cellSpan colSpan="1" rowSpan="1"/>'
                       f'<hp:cellSz width="{widths[ci]}" height="0"/><hp:cellMargin left="510" right="510" top="141" bottom="141"/></hp:tc>')
        trs.append("<hp:tr>" + "".join(tcs) + "</hp:tr>")
    tbl = (f'<hp:tbl id="{tid()}" zOrder="0" numberingType="TABLE" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" pageBreak="CELL" repeatHeader="1" rowCnt="{len(rows)}" colCnt="{ncol}" cellSpacing="0" borderFillIDRef="6" noAdjust="0">'
           f'<hp:sz width="{WIDTH}" widthRelTo="ABSOLUTE" height="{2200*len(rows)}" heightRelTo="ABSOLUTE" protect="0"/>'
           f'<hp:pos treatAsChar="0" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="COLUMN" vertAlign="TOP" horzAlign="CENTER" vertOffset="0" horzOffset="0"/>'
           f'<hp:outMargin left="0" right="0" top="0" bottom="0"/><hp:inMargin left="540" right="540" top="0" bottom="0"/>{"".join(trs)}</hp:tbl>')
    return (f'<hp:p id="0" paraPrIDRef="{P["tbl"]}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="1">{tbl}</hp:run>'
            f'</hp:p>')

def split_row(line):
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    return cells

# ── 조판 지시어 (지시어를 쓴 문서에서만 작동)
#   <!-- hwpx:notitle -->              첫 줄 # 제목을 본문에 찍지 않는다(제목은 메타데이터로만)
#   <!-- hwpx:pagebreak -->            다음 문단을 새 쪽에서 시작
#   <!-- hwpx:pagenum roman|digit -->  다음 문단이 있는 쪽부터 쪽 번호를 1로 다시 매기고, 아래 가운데에 로마자(i)/아라비아 숫자로 찍는다
#   <!-- hwpx:hidepagenum -->          다음 문단이 있는 쪽의 쪽 번호를 감춘다
#   <!-- hwpx:center --> … <!-- hwpx:/center -->  줄마다 가운데 정렬 문단. '!! ' 큰 제목, '! ' 중간 제목, 빈 줄은 빈 문단
#   <!-- hwpx:paper a4 -->             용지를 A4로(좌우 여백을 줄여 본문 너비는 그대로)
#   <!-- hwpx:pageimage 경로.png -->   그림 한 장을 그 쪽 용지 전체에 놓는다(원본 쪽을 그대로 싣는 용도). 경로는 md 파일 기준
#   <!-- hwpx:skip --> … <!-- hwpx:/skip -->  md에는 남기고 hwpx에는 싣지 않는다(그림으로 실은 쪽의 글자 등)
#   <!-- hwpx:figure 경로.png [dpi] -->  본문 그림: 가운데 정렬 문단에 글자처럼 넣는다. 크기는 원본 해상도(기본 200dpi) 기준, 본문 너비를 넘으면 줄인다
DIRECTIVE = re.compile(r"^<!--\s*hwpx:(\S+)\s*(.*?)\s*-->$")
PAGENUM_FMT = {"roman": "ROMAN_SMALL", "digit": "DIGIT"}
A4 = (59528, 84186)
_IMAGES = []   # convert()가 채우고 write_hwpx()가 BinData로 넣는다: [(id, 바이트)]

def _png_size(b):
    import struct
    return struct.unpack(">II", b[16:24])

def pic_xml(img_id, data, page_w, page_h, inline=False):
    pw, ph = _png_size(data)
    w, h = page_w, page_h
    para, wrap = (P["center"], "TOP_AND_BOTTOM") if inline else (P["body"], "IN_FRONT_OF_TEXT")
    return (f'<hp:p id="0" paraPrIDRef="{para}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="1">'
            f'<hp:pic id="{tid()}" zOrder="0" numberingType="PICTURE" textWrap="{wrap}" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" href="" groupLevel="0" instid="{tid()}" reverse="0">'
            f'<hp:offset x="0" y="0"/><hp:orgSz width="{w}" height="{h}"/><hp:curSz width="{w}" height="{h}"/>'
            f'<hp:flip horizontal="0" vertical="0"/><hp:rotationInfo angle="0" centerX="{w // 2}" centerY="{h // 2}" rotateimage="1"/>'
            f'<hp:renderingInfo><hc:transMatrix e1="1" e2="0" e3="0" e4="0" e5="1" e6="0"/>'
            f'<hc:scaMatrix e1="1" e2="0" e3="0" e4="0" e5="1" e6="0"/><hc:rotMatrix e1="1" e2="0" e3="0" e4="0" e5="1" e6="0"/></hp:renderingInfo>'
            f'<hc:img binaryItemIDRef="{img_id}" bright="0" contrast="0" effect="REAL_PIC" alpha="0"/>'
            f'<hp:imgRect><hc:pt0 x="0" y="0"/><hc:pt1 x="{w}" y="0"/><hc:pt2 x="{w}" y="{h}"/><hc:pt3 x="0" y="{h}"/></hp:imgRect>'
            f'<hp:imgClip left="0" right="{pw * 75}" top="0" bottom="{ph * 75}"/><hp:inMargin left="0" right="0" top="0" bottom="0"/>'
            f'<hp:imgDim dimwidth="{pw * 75}" dimheight="{ph * 75}"/><hp:effects/>'
            f'<hp:sz width="{w}" widthRelTo="ABSOLUTE" height="{h}" heightRelTo="ABSOLUTE" protect="0"/>' +
            (f'<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="COLUMN" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>' if inline else
             f'<hp:pos treatAsChar="0" affectLSpacing="0" flowWithText="0" allowOverlap="1" holdAnchorAndSO="0" vertRelTo="PAPER" horzRelTo="PAPER" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>') +
            f'<hp:outMargin left="0" right="0" top="0" bottom="0"/></hp:pic></hp:run></hp:p>')

def _apply_pending(body, marks):
    """marks: [(문단 위치, 'break' | ctrl xml)] → 해당 문단에 쪽 나눔 속성·조판 부호를 넣는다."""
    for idx, what in marks:
        if idx >= len(body): continue
        p = body[idx]
        if what == "break":
            body[idx] = p.replace('pageBreak="0"', 'pageBreak="1"', 1)
        else:
            k = p.index(">") + 1
            body[idx] = p[:k] + f'<hp:run charPrIDRef="1">{what}</hp:run>' + p[k:]

def convert(md_text, doc_title=None, base=None):
    md_text = rename(md_text)
    lines = md_text.split("\n")
    body = []; preview = []
    title = None
    notitle = False; marks = []; center = False; skip = False; paper = None
    _IMAGES.clear()
    i = 0
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        d = DIRECTIVE.match(s)
        if d and d.group(1) == "/skip": skip = False; i += 1; continue
        if skip: i += 1; continue
        if d:
            cmd, arg = d.group(1), d.group(2)
            if cmd == "notitle": notitle = True
            elif cmd == "skip": skip = True
            elif cmd == "paper":
                if arg != "a4": raise ValueError(f"지원하지 않는 용지: {arg}")
                paper = A4
            elif cmd == "pageimage":
                data = (pathlib.Path(base or ".") / arg).read_bytes()
                img_id = f"image{len(_IMAGES) + 1}"; _IMAGES.append((img_id, data))
                pw, ph = paper or (61200, 79200)
                body.append(pic_xml(img_id, data, pw, ph))
            elif cmd == "figure":
                parts = arg.split()
                data = (pathlib.Path(base or ".") / parts[0]).read_bytes()
                dpi = int(parts[1]) if len(parts) > 1 else 200
                img_id = f"image{len(_IMAGES) + 1}"; _IMAGES.append((img_id, data))
                pw, ph = _png_size(data)
                w, h = pw * 7200 // dpi, ph * 7200 // dpi
                if w > WIDTH: h = h * WIDTH // w; w = WIDTH
                body.append(pic_xml(img_id, data, w, h, inline=True))
            elif cmd == "pagebreak": marks.append((len(body), "break"))
            elif cmd == "pagenum":
                marks.append((len(body), '<hp:ctrl><hp:newNum num="1" numType="PAGE"/></hp:ctrl>'
                                         f'<hp:ctrl><hp:pageNum pos="BOTTOM_CENTER" formatType="{PAGENUM_FMT[arg]}" sideChar=""/></hp:ctrl>'))
            elif cmd == "hidepagenum":
                marks.append((len(body), '<hp:ctrl><hp:pageHiding hideHeader="0" hideFooter="0" hideMasterPage="0" hideBorder="0" hideFill="0" hidePageNum="1"/></hp:ctrl>'))
            elif cmd == "center": center = True
            elif cmd == "/center": center = False
            else: raise ValueError(f"알 수 없는 지시어: {s}")
            i += 1; continue
        if center:
            if s.startswith("!! "): body.append(p_xml([(s[3:], C["title"])], P["center"]))
            elif s.startswith("! "): body.append(p_xml([(s[2:], C["h2"])], P["center"]))
            else: body.append(p_xml(runs(s, C["body"], C["bold"], C["code"]) if s else [], P["center"]))
            if s: preview.append(s.lstrip("! "))
            i += 1; continue
        if not s or s == "---":
            i += 1; continue
        # 코드 블록
        if s.startswith("```"):
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                body.append(p_xml([(lines[i], C["code"])], P["code"], 1500)); preview.append(lines[i]); i += 1
            i += 1; continue
        # 표
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|\s*:?-+", lines[i + 1].strip()):
            rows = [split_row(s)]; i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i].strip())); i += 1
            body.append(table_xml(rows)); preview.extend(" | ".join(r) for r in rows); continue
        # 인용 블록
        if s.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                t = lines[i].strip()[1:].strip()
                if t.startswith("|"):   # 인용 안의 표는 표로
                    if buf: body.append(p_xml(runs(" ".join(buf), C["quote"], C["qbold"], C["code"]), P["quote"], 1700)); preview.append(" ".join(buf)); buf = []
                    rows = []
                    while i < len(lines) and lines[i].strip().startswith(">") and lines[i].strip()[1:].strip().startswith("|"):
                        r = lines[i].strip()[1:].strip()
                        if not re.match(r"^\|\s*:?-+", r): rows.append(split_row(r))
                        i += 1
                    body.append(table_xml(rows)); continue
                if t == "":
                    if buf: body.append(p_xml(runs(" ".join(buf), C["quote"], C["qbold"], C["code"]), P["quote"], 1700)); preview.append(" ".join(buf)); buf = []
                else: buf.append(t)
                i += 1
            if buf: body.append(p_xml(runs(" ".join(buf), C["quote"], C["qbold"], C["code"]), P["quote"], 1700)); preview.append(" ".join(buf))
            continue
        # 제목
        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            lvl, t = len(m.group(1)), m.group(2).strip()
            if lvl == 1 and title is None:
                title = t; i += 1; continue
            if lvl == 1: body.append(p_xml([(t, C["h1"])], P["h"], 2335))
            elif lvl == 2: body.append(p_xml([(t, C["h2"])], P["h"], 2000))
            else: body.append(p_xml(runs(t, C["h3"], C["h3"], C["code"]), P["h3"]))
            preview.append(t); i += 1; continue
        # 목록
        m = re.match(r"^(\s*)([-*]|\d+[.)])\s+(.*)$", ln)
        if m:
            mark = "• " if m.group(2) in "-*" else m.group(2) + " "
            body.append(p_xml([(mark, C["body"])] + runs(m.group(3), C["body"], C["bold"], C["code"]), P["list"])); preview.append(mark + m.group(3)); i += 1; continue
        # 일반 단락 (연속 줄 병합; <br>는 단락 분리)
        buf = [s]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|>|\||```|---|\s*([-*]|\d+[.)])\s)", lines[i]):
            buf.append(lines[i].strip()); i += 1
        for seg in re.split(r"<br\s*/?>", " ".join(buf)):
            if seg.strip():
                body.append(p_xml(runs(seg.strip(), C["body"], C["bold"], C["code"]), P["body"])); preview.append(seg.strip())
    _apply_pending(body, marks)
    title = doc_title or title or "문서"
    shown = "" if notitle else f'<hp:run charPrIDRef="{C["title"]}"><hp:t>{esc(title)}</hp:t></hp:run>'
    secpr = SECPR_RUN
    if paper:   # A4: 용지 크기를 바꾸고 좌우 여백으로 본문 너비(WIDTH)를 유지
        lr = (paper[0] - WIDTH) // 2
        secpr = re.sub(r'width="61200" height="79200"', f'width="{paper[0]}" height="{paper[1]}"', secpr)
        secpr = re.sub(r'left="5670" right="5670"', f'left="{lr}" right="{paper[0] - WIDTH - lr}"', secpr)
    first = (f'<hp:p id="3121190098" paraPrIDRef="{P["center"]}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">{secpr}'
             f'<hp:run charPrIDRef="1"/>{shown}'
             f'</hp:p>')
    sec = SEC_NS + first + "".join(body) + "</hs:sec>"
    return sec, title, "\n".join([title] + preview)[:4000]

def write_hwpx(sec_xml, prv_text, out_path):
    ET.fromstring(sec_xml.encode("utf-8"))  # 정형성 검사
    with zipfile.ZipFile(out_path, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), (REF / "mimetype").read_bytes(), compress_type=zipfile.ZIP_STORED)
        for rel in ["version.xml", "settings.xml", "META-INF/container.xml", "META-INF/container.rdf", "META-INF/manifest.xml",
                    "Contents/header.xml", "Preview/PrvImage.png"]:
            z.writestr(rel, (REF / rel).read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
        hpf = (REF / "Contents/content.hpf").read_text(encoding="utf-8")
        if _IMAGES:
            items = "".join(f'<opf:item id="{i}" href="BinData/{i}.png" media-type="image/png" isEmbeded="1"/>' for i, _ in _IMAGES)
            hpf = hpf.replace("</opf:manifest>", items + "</opf:manifest>")
            for i, data in _IMAGES:
                z.writestr(f"BinData/{i}.png", data, compress_type=zipfile.ZIP_STORED)
        z.writestr("Contents/content.hpf", hpf.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("Contents/section0.xml", sec_xml.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("Preview/PrvText.txt", prv_text.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)

if __name__ == "__main__":
    src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    title = sys.argv[3] if len(sys.argv) > 3 else None
    sec, t, prv = convert(src.read_text(encoding="utf-8"), title)
    write_hwpx(sec, prv, dst)
    print(f"{dst.name}  ← {src.name}  [{t}]  {dst.stat().st_size//1024} KB")
