"""공고 상세 페이지를 헤드리스 브라우저로 읽는다. 창은 뜨지 않는다.

사용: uv run --with playwright python read_page.py <저장 폴더> <URL> [URL ...]   (한 번에 최대 5개)
- 페이지와 iframe의 글자를 <저장 폴더>/<번호>.txt 로 저장한다.
- 본문이 이미지인 공고를 위해 큰 이미지가 있으면 <번호>_img<n>.png 로 저장한다.
- 로그인, CAPTCHA, 차단은 우회하지 않는다.
"""
import glob
import os
import sys
import time

from playwright.sync_api import Error, sync_playwright

MAX_URLS = 5
BIG_IMAGE = "i => i.naturalWidth >= 500 && i.naturalHeight >= 500"


def launch(p):
    """headless=True로만 실행한다. 맞는 버전이 없으면 이미 설치된 헤드리스 전용 브라우저를 쓴다."""
    try:
        return p.chromium.launch(headless=True)
    except Error as first:
        root = os.environ.get("PLAYWRIGHT_BROWSERS_PATH") or os.path.expanduser("~/.cache/ms-playwright")
        for exe in sorted(glob.glob(f"{root}/chromium_headless_shell-*/*/*headless*shell*"), reverse=True):
            if os.path.isfile(exe) and os.access(exe, os.X_OK):
                return p.chromium.launch(headless=True, executable_path=exe)
        sys.exit("헤드리스 브라우저가 없습니다. 사용자에게 묻고 설치하세요: "
                 "uv run --with playwright playwright install --only-shell chromium\n" + str(first)[:200])


def read(page, url, out, n):
    res = page.goto(url, wait_until="domcontentloaded", timeout=40000)
    status = res.status if res else 0
    if status >= 400:
        print(f"[{n}] 접근 실패 {status}: {url} (우회하지 않음)")
        return
    page.wait_for_timeout(4000)
    texts, images = [], 0
    for frame in page.frames:
        try:
            text = frame.evaluate("document.body ? document.body.innerText : ''").strip()
            big = [i for i in frame.query_selector_all("img") if i.evaluate(BIG_IMAGE)]
        except Error:
            continue
        if text:
            texts.append(f"--- {frame.url[:120]}\n{text}")
        for img in big[:4]:
            try:
                img.screenshot(path=f"{out}/{n}_img{images}.png", timeout=8000)
                images += 1
            except Error:
                pass
    path = f"{out}/{n}.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(url + "\n\n" + "\n\n".join(texts))
    print(f"[{n}] {status} {page.title()[:60]} | {path} ({sum(map(len, texts))}자) | 이미지 {images}개")


def main():
    if len(sys.argv) < 3 or len(sys.argv) > 2 + MAX_URLS:
        sys.exit(__doc__)
    out, urls = sys.argv[1], sys.argv[2:]
    if not all(u.startswith(("https://", "http://")) for u in urls):
        sys.exit("http(s) 주소만 읽습니다.")
    os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        browser = launch(p)
        page = browser.new_context(locale="ko-KR", viewport={"width": 1100, "height": 1600}).new_page()
        for n, url in enumerate(urls, 1):
            try:
                read(page, url, out, n)
            except Error as e:
                print(f"[{n}] 오류: {url} {str(e)[:150]}")
            time.sleep(2)
        browser.close()


if __name__ == "__main__":
    main()
