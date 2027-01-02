from pathlib import Path
import config
from step2_chunk import load_documents
from step3_index import build_index
from step4_retrieve import Retriever

questions = [
    ('Як безпечно зберігати паролі?', 'password-storage'),
    ('How do I protect session cookies with HttpOnly?', 'session-management'),
    ('How do parameterized queries prevent SQL injection?', 'sql-injection'),
    ('What data should be excluded from application logs?', 'logging'),
    ('How should uploaded file extensions be validated?', 'file-upload'),
    ('Як зварити суп?', '-'), ('What is the capital of GB?', '-'),
    ('Як посадити ялинку?', '-')]
base = config.COLLECTION
for size in (1500, 500, 3000):
    config.CHUNK_SIZE = size
    config.COLLECTION = base if size==1500 else base+'_'+str(size)
    chunks = load_documents()
    assert max(len(c['text']) for c in chunks)<=size
    count = build_index(chunks,reset=True,batch=12)
    assert count==len(chunks)
    r = Retriever()
    lines=[f'# {size} символів · {count} фрагментів','', '|Запит|Очікуваний документ|Перший результат|Схожість|','|---|---|---|---:|']
    scores=[]
    for q,expected in questions[:8 if size==1500 else 5]:
        top=r.search(q)[0]
        scores.append(top['similarity'])
        lines.append(f"|{q}|{expected}|{top['metadata']['doc']}|{scores[-1]:.4f}|")
    if size==1500:
        low, high=max(scores[5:]),min(scores[:5])
        lines+=['',f'Максимум сторонніх {low:.4f}, мінімум тематичних {high:.4f}. Середина {(low+high)/2:.4f}.']
    Path(f'results-{size}.md').write_text('\n'.join(lines),encoding='utf8')
    print(lines[-1])
