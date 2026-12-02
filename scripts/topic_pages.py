"""주제형 키워드(지역 없음) → data/topic-pages.json. 입력: keywords/ 아래 '주제키워드' xlsx (키워드 시트, 위에서부터).
  python -I scripts/topic_pages.py [개수=2000]   다시 돌려도 같은 결과."""
import json, os, re, sys
from openpyxl import load_workbook
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
XL = [f for f in os.listdir(os.path.join(R, 'keywords')) if '주제키워드' in f][0]
have = {p['slug'] for p in json.load(open(os.path.join(R, 'data', 'site-pages.json'), encoding='utf-8'))['pages']}
# 남의 상호·제품명, 지역, 교육·창업·판매처 검색어는 페이지로 만들지 않는다
BAD = re.compile('진성|윈가드|닷컴|마산|프로젝트방충망|대장|초롬|부부|향남|장유|진영|전기|고구려|진해|아저씨|집엔|봉담|브랜드|기린|바나나|이지|명지|대한|무지개|kcc|학원|덕소|한샘|아마존|달인|스위치|사업|기술|정관|nk|세이프존|js|다우|119|영림|협회|교육|배우기|회사|한화|부업|한반도|생활의달인|파는곳|구매|구입|교육|창업|커튼|블라인드|자동문|특수|고급|한국|lg|이건|pj|도어클로저|만들기|교체시기방충망', re.I)
PLACE = ['거실', '주방', '화장실', '사무실', '상가', '식당', '원룸', '오피스텔', '주택', '1층', '테라스', '실외기실', '안방', '아이방', '다용도실', '복도', '빌라', '전원주택', '펜션', '카페']
INT = ['교체', '교체 비용', '설치', '설치 비용', '수리', '셀프 교체', '종류', '추천', '청소', '사이즈', '틈새', '벌레']
out, seen = [], set()
for kw, *_ in load_workbook(os.path.join(R, 'keywords', XL), read_only=True)['키워드'].iter_rows(min_row=2, values_only=True):
    kw = re.sub(r'\s+', ' ', str(kw)).strip(); slug = kw.replace(' ', '-')
    if not kw or slug in have or slug in seen or re.search(r'[/?#%]', slug) or BAD.search(kw.replace(' ', '')): continue
    seen.add(slug); out.append({'kw': kw, 'slug': slug})
    if len(out) >= N: break
for pl in PLACE:                                   # 뺀 만큼 장소 × 의도 조합으로 채운다(검색수 조회 안 함)
    for it in INT:
        kw = f'{pl} 방충망 {it}'; slug = kw.replace(' ', '-')
        if len(out) < N and slug not in seen and slug not in have: seen.add(slug); out.append({'kw': kw, 'slug': slug})
json.dump({'pages': out}, open(os.path.join(R, 'data', 'topic-pages.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(out))
