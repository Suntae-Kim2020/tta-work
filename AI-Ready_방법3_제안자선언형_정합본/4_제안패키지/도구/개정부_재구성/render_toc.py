# -*- coding: utf-8 -*-
"""개정부 hwpx → (한글 COM) PDF → 목차 쪽 번호 계산 → 재조립·재변환 → 재조판 → 목차와 실제 쪽 대조.
실행: python render_toc.py 1530   (도구/개정부_재구성 에서, 한글 2024 필요)
"""
import subprocess, sys, json, time, pathlib, importlib.util
sys.stdout.reconfigure(encoding="utf-8")
HERE = pathlib.Path(__file__).resolve().parent
PKG = HERE.parent.parent
ROOT = PKG.parent.parent
code = sys.argv[1]
d = next(p for p in PKG.iterdir() if p.is_dir() and p.name.startswith(code + "_"))
md, hwpx, pdf = (d / f"2_표준초안_AI-Ready개정부.{x}" for x in ("md", "hwpx", "pdf"))
spec = importlib.util.spec_from_file_location("md2hwpx", ROOT / "최종산출물" / "도구" / "md2hwpx.py")
m2h = importlib.util.module_from_spec(spec); spec.loader.exec_module(m2h)

def build():
    subprocess.run([sys.executable, str(HERE / f"build_{code}.py")], check=True, capture_output=True)
    sec, _, prv = m2h.convert(md.read_text(encoding="utf-8"), base=md.parent)
    m2h.write_hwpx(sec, prv, hwpx)

def render():
    log = HERE / f".render_{code}.log"
    if pdf.exists(): pdf.unlink()
    pr = subprocess.Popen(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(HERE / "hwp2pdf.ps1"),
                           "-src", str(hwpx), "-out", str(pdf), "-log", str(log)])
    t0 = time.time()
    while pr.poll() is None:
        if time.time() - t0 > 300: pr.kill(); raise SystemExit("조판 시간 초과")
        out = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(HERE / "approve.ps1"), "-target", str(hwpx)],
                             capture_output=True, text=True, encoding="utf-8", errors="replace").stdout.strip()
        if "OTHER:" in out: print("예상하지 못한 한글 창:", out)
        time.sleep(3)
    print(log.read_text(encoding="utf-8-sig").replace("\n", " | ")); log.unlink()
    if not pdf.exists(): raise SystemExit("PDF가 만들어지지 않았다")

def pages(out):
    subprocess.run([sys.executable, str(HERE / "toc_pages.py"), str(pdf), str(md), str(out)], check=True, capture_output=True)
    return json.loads(pathlib.Path(out).read_text(encoding="utf-8"))

target = HERE / f"pages_{code}.json"
build(); render()
p1 = pages(target)                 # 1차: 실제 쪽을 읽어 목차 값으로 저장
build(); render()                  # 2차: 목차를 채워 다시 조판
p2 = pages(HERE / f".check_{code}.json"); (HERE / f".check_{code}.json").unlink()
bad = [(k, p1[k], p2.get(k)) for k in p1 if p1[k] != p2.get(k)]
print("목차 항목", len(p1), "· 불일치", bad or "없음")
if bad:   # 목차 숫자 폭 변화로 쪽이 밀린 경우 한 번 더
    target.write_text(json.dumps(p2, ensure_ascii=False, indent=0), encoding="utf-8"); build(); render()
    p3 = pages(HERE / f".check_{code}.json"); (HERE / f".check_{code}.json").unlink()
    print("재시도 불일치", [(k, p2[k], p3.get(k)) for k in p2 if p2[k] != p3.get(k)] or "없음")
