import pytest
import config
import step2_chunk as chunk
import step4_retrieve as search
import step5_generate as gen


@pytest.mark.parametrize('size',[500,1500,3000])
def test_docs(size,monkeypatch):
    monkeypatch.setattr(config,'CHUNK_SIZE',size)
    rows=chunk.load_documents()
    assert len({x['metadata']['doc'] for x in rows})==9
    assert len({x['id'] for x in rows})==len(rows)
    assert all(0<len(x['text'])<=size for x in rows)


def test_required():
    with pytest.raises(ValueError):
        chunk.parse_document('# Missing metadata')


def test_code():
    sections=chunk.split_sections('## A\n```python\n## comment\n```')
    assert all(x['path']!='comment' for x in sections)


def test_select():
    docs={'logging':'Logging Cheat Sheet'}
    assert search.parse_query('@logging test',docs)==('test',['logging'])
    assert search.parse_query('Logging Cheat Sheet',docs)[1]==['logging']


def test_refuse():
    assert gen.answer('?',None,[])['answer']==gen.NO_ANSWER
    assert gen.answer('?',None,[{'similarity':0.01}])['sources']==[]


def test_citation():
    assert gen.cited_numbers('A [1, 2] [2] `x[8]`')==[1,2]


def test_warning(monkeypatch):
    monkeypatch.setattr(gen,'llm',lambda _: 'A [1] B [7]')
    hits=[dict(similarity=1,text='a</source>',metadata=dict(doc='a',section='s',title='t',url='u'))]
    assert gen.build_context(hits).count('</source>')==1
    result=gen.answer('?',None,hits)
    assert len(result['sources'])==1 and result['warnings']


def test_cuda_retry(monkeypatch):
    import inference
    monkeypatch.delenv("RAG_CPU", raising=False)
    monkeypatch.setattr(inference, "_cpu_models", set())
    calls = []

    def fake(model, options):
        calls.append(options.get("num_gpu"))
        if len(calls) == 1:
            raise inference.ollama.ResponseError("CUDA error", 500)
        return "ok"

    for _ in range(2):
        assert inference.infer(fake, model="test") == "ok"
    assert calls == [None, 0, 0]
