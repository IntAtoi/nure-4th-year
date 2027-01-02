from pathlib import Path
import re, html, datetime
from config import RAW_DIR, DOCS_DIR
DOCS_DIR.mkdir(exist_ok=True)
report=['# Підготовка OWASP','', 'Оригінали збережено без змін. У робочих копіях поза кодом прибрано адреси Markdown-посилань, HTML та ілюстрації. Схеми журналювання та сесій замінено короткими описами. Зіставлено заголовки H2 з HTML після нормалізації пробілів і регістру.', '', '|Файл|H2|Вилучені розділи|Розбіжності H2 до очищення|','|---|---:|---|---|']
def norm(s):
    return ' '.join(html.unescape(re.sub('<[^>]+>', '',s)).strip(' ¶').replace('`','').lower().split())
for p,slug,topic in zip(sorted(RAW_DIR.glob('*.md')), 'authentication xss-prevention file-upload input-validation llm-prompt-injection logging password-storage session-management sql-injection'.split(),'authentication injection files validation ai monitoring authentication sessions injection'.split(),strict=True):
    src=p.read_text(encoding='utf8')
    title=src.splitlines()[0][2:]
    url='https://cheatsheetseries.owasp.org/cheatsheets/'+p.stem+'.html'
    meta=f"""---
title: {title}
slug: {slug}
url: {url}
source: https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/{p.name}
topic: {topic}
accessed: {datetime.date.today()}
license: CC BY-SA 4.0
---

"""
    out=[]; skip=0; fence=''; removed=[]; heads=[]; kept=0
    for line in src.splitlines():
        if fence or line.lstrip().startswith(('```','~~~')):
            if not skip:out.append(line)
            if not fence:fence=line.lstrip()[:3]
            elif line.strip().startswith(fence):fence=''
            continue
        m=re.match(r'^(#+) (.*)',line)
        if m:
            depth=len(m[1])
            if depth==2:heads.append(norm(m[2]))
            if depth<=skip:skip=0
            if m[2].lower() in ('references','related articles'):
                removed.append(m[2]);skip=depth
            if depth==2 and not skip:kept+=1
        if skip:continue
        line=re.sub(r'!\[[^\]]*\]\([^)]+\)', 'Logging middleware records application events.' if slug=='logging' else 'Session management connects authentication with access control.',line)
        def clean(m):
            if m[0].startswith('`'):return m[0]
            return m[1] or ''
        out.append(re.sub(r'`+[^`\n]*`+|\[([^\]]+)\]\((?:[^()]|\([^()]*\))*\)|</?[a-zA-Z][^>]*>',clean,line))
    assert not fence
    cached=Path('data/pages')/(p.stem+'.html')
    if not cached.exists():
        from urllib.request import Request, urlopen
        cached.parent.mkdir(parents=True, exist_ok=True)
        with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=30) as response:
            cached.write_bytes(response.read())
    page=cached.read_text(encoding='utf8')
    web=[norm(x) for x in re.findall(r'<h2[^>]*>(.*?)</h2>',page,re.S)]
    diff=set(web)^set(heads)
    report.append(f"|{slug}.md|{kept}|{', '.join(removed) or '—'}|{', '.join(sorted(diff)) or 'немає'}|")
    (DOCS_DIR/(slug+'.md')).write_text(meta+'\n'.join(out)+'\n',encoding='utf8')
Path('sources.md').write_text('\n'.join(report),encoding='utf8')

