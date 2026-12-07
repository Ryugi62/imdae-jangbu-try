#!/usr/bin/env python3
"""체험 입구 정적 페이지 생성. 사용: python3 build.py  → docs/ 에 <코드>/index.html (+ 루트)."""
import json, os, shutil, urllib.parse as up
HERE = os.path.dirname(os.path.abspath(__file__))
CONTACT = "contact@oaksoo.com"
KMONG = "https://kmong.com/gig/827995"
BASE = "https://ryugi62.github.io/imdae-jangbu-try"

def mailto(code):
    subj = f"[임대장부 체험 {code}] 무료로 써 보겠습니다"
    body = "업체명:\n받을 분 성함:\n(이 메일로 장부 사본 링크를 답장해 드려요)"
    return f"mailto:{CONTACT}?subject={up.quote(subj)}&body={up.quote(body)}"

CSS = """
:root{--b:#1b64da;--t:#191f28;--s:#4e5968;--g:#f2f4f6;--l:#e5e8eb}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:-apple-system,"Apple SD Gothic Neo","Pretendard","Malgun Gothic",sans-serif;color:var(--t);font-size:17px;line-height:1.65;background:#fff;padding-bottom:96px}
main{max-width:640px;margin:0 auto;padding:0 20px}
section{padding:32px 0;border-bottom:1px solid var(--l)}section:last-of-type{border:0}
h1{font-size:28px;line-height:1.35;margin:40px 0 12px;font-weight:800}
h2{font-size:22px;line-height:1.4;margin:0 0 12px;font-weight:700}
p{margin:0 0 12px;color:var(--s)}
.lead{font-size:18px}
.btn{display:flex;align-items:center;justify-content:center;min-height:56px;border-radius:16px;background:var(--b);color:#fff;font-size:18px;font-weight:700;text-decoration:none;padding:0 20px;text-align:center}
.btn:focus-visible,a:focus-visible{outline:3px solid #7ab0ff;outline-offset:2px}
.ghost{background:var(--g);color:var(--t)}
.cta{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid var(--l);padding:12px 20px calc(12px + env(safe-area-inset-bottom))}
.cta .btn{max-width:600px;margin:0 auto}
ol.steps{list-style:none;margin:0;padding:0}
ol.steps li{display:flex;gap:12px;margin:0 0 14px;color:var(--s)}
.n{flex:0 0 28px;height:28px;border-radius:14px;background:var(--b);color:#fff;font-weight:700;text-align:center;line-height:28px;font-size:15px}
figure{margin:12px 0 0}
.shot{overflow-x:auto;border:1px solid var(--l);border-radius:16px;background:#fff}
.shot img{display:block;width:900px;max-width:none;height:auto}.shot.fit img{width:100%;max-width:100%}
figcaption{font-size:15px;color:var(--s);margin-top:8px}
.card{background:var(--g);border-radius:16px;padding:16px 18px;margin:12px 0}
.card p{margin:0}
.price{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px solid var(--l);color:var(--t)}
.price span:last-child{font-weight:700;white-space:nowrap}
small,.fine{font-size:15px;color:var(--s)}
@media(prefers-color-scheme:dark){:root{--t:#f2f4f6;--s:#b0b8c1;--g:#2b2f36;--l:#3a3f47}body{background:#17171c;color:#f2f4f6}.cta{background:#17171c}.shot{background:#fff}.ghost{background:#2b2f36;color:#f2f4f6}}
"""

def page(code, label):
    m = mailto(code)
    return f"""<!doctype html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>임대장부 — 무료로 써 보기</title>
<meta name="description" content="장비·가설재 임대 장부. 구글시트, 월 이용료 0원. 무료로 써 보실 수 있어요.">
<style>{CSS}</style></head><body data-entry="{code}">
<main>
<section>
<h1>어느 장비가 어느 현장에,<br>며칠 나갔는지 한 장부에서</h1>
<p class="lead">쓰시던 엑셀처럼 한 줄씩 적으면 거래명세서와 안 돌아온 장비 표가 만들어져요. 구글시트라서 월 이용료는 0원이에요.</p>
<a class="btn" id="try" href="{m}">무료로 써 보기</a>
<p class="fine" style="margin-top:12px">누르면 메일 앱이 열려요. 보내 주시면 장부 사본 링크를 답장해 드려요.</p>
</section>
<section>
<h2>이렇게 써요</h2>
<ol class="steps">
<li><span class="n">1</span><span>「무료로 써 보기」를 눌러 메일을 보내요. 제목은 그대로 두세요.</span></li>
<li><span class="n">2</span><span>답장으로 온 링크를 열고 「사본 만들기」를 눌러요. 사본은 사장님 구글 계정 소유예요.</span></li>
<li><span class="n">3</span><span>연습용 줄을 한 번 눌러 보고, 지우고, 사장님 자료를 적어요.</span></li>
</ol>
<div class="card"><p>처음 한 번, 구글이 「권한 확인」을 물어요. 이 장부 파일 하나만 읽고 쓰는 권한이에요.</p></div>
</section>
<section>
<h2>한 줄 적으면</h2>
<p>장비가 나간 날, 돌아온 날, 잃어버린 일을 한 줄씩 적어요. 맨 오른쪽 칸에 남은 수량과 상태가 저절로 채워져요.</p>
<figure><div class="shot fit" role="img" aria-label="장부의 출고회수 시트 화면. 날짜, 구분, 품목, 수량, 남은 수량, 상태 칸"><img src="../assets/ledger-out.png" alt="출고회수 시트에 한 줄씩 적은 화면. 맨 오른쪽에 남은 수량과 OK 상태가 채워져 있어요" width="750" height="395"></div>
<figcaption>예시 화면(가설재 임대 데모 데이터). 장비는 품목 칸에 장비 이름을 적으면 돼요</figcaption></figure>
</section>
<section>
<h2>거래명세서는 이렇게 나와요</h2>
<p>거래처와 기간만 고르면 현장별, 장비별로 나간 일수와 금액이 계산돼요.</p>
<figure><div class="shot" tabindex="0" role="img" aria-label="장부의 거래명세서 시트 화면"><img src="../assets/ledger-statement.png" alt="거래명세서 시트. 현장명, 품목명, 수량, 시작일, 종료일, 일수, 일대, 기본료가 줄마다 계산돼 있어요" width="1690" height="445"></div>
<figcaption>예시 화면(가설재 임대 데모 데이터). 옆으로 밀어 볼 수 있어요</figcaption></figure>
</section>
<section>
<h2>직접 옮기기 어려우면</h2>
<p>무료 체험은 빈 장부 사본으로 직접 써 보는 거예요. 쓰시던 엑셀을 옮겨 넣고 양식을 맞추는 일은 유료 패키지에서 해 드려요. 결제는 크몽 안전결제로만 받아요. 이 페이지에는 결제나 카드 입력이 없어요.</p>
<div><div class="price"><span>셀프 (빈 장부 + 설명서)</span><span>4만 9천 원</span></div><div class="price"><span>설치 (엑셀 옮겨 넣기)</span><span>35만 원</span></div><div class="price"><span>완성 (양식 맞춤)</span><span>80만 원</span></div></div>
<p class="fine" style="margin-top:8px">가격은 2026-12-03 크몽 상품 페이지 기준이에요.</p>
<a class="btn ghost" href="{KMONG}" rel="noopener">크몽에서 가격 보기 (결제용)</a>
</section>
<section>
<h2>연락처</h2>
<p>루미아 · 대표 김태걸<br>메일 <a href="mailto:{CONTACT}">{CONTACT}</a></p>
<p class="fine">이 페이지는 이름, 연락처 입력창과 쿠키가 없어요. 우편은 공공데이터포털에 공개된 건설기계 사업자 현황(대여업)의 주소로 보냈어요. 우편을 더 받고 싶지 않으시면 위 메일로 알려 주세요.</p>
</section>
</main>
<div class="cta"><a class="btn" id="try2" href="{m}">무료로 써 보기</a></div>
</body></html>
"""

def build():
    out = os.path.join(HERE, "docs")
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(out, "assets"))
    regions = json.load(open(os.path.join(HERE, "regions.json"), encoding="utf-8"))
    for code, label in regions.items():
        d = out if code == "web" else os.path.join(out, code)
        os.makedirs(d, exist_ok=True)
        html = page(code, label)
        if code == "web":
            html = html.replace('"../assets/', '"assets/')
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(html)
    return out

if __name__ == "__main__":
    print(build())
