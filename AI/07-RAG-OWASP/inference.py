"""Local inference with a CPU retry for CUDA runner failures."""
import logging
import os

import ollama

_cpu_models = set()


def infer(method, *, model, options=None, **kwargs):
    opts = dict(options or {})
    if model in _cpu_models or os.getenv("RAG_CPU") == "1":
        opts["num_gpu"] = 0
    try:
        return method(model=model, options=opts, **kwargs)
    except ollama.ResponseError as exc:
        if opts.get("num_gpu") == 0 or "cuda" not in str(exc).lower():
            raise
        logging.warning("CUDA failed for %s. Retrying on CPU.", model)
        result = method(model=model, options={**opts, "num_gpu": 0}, **kwargs)
        _cpu_models.add(model)
        return result
