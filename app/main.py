from fastapi import FastAPI,HTTPException
from .schemas import Query
from .guardrails import check_input,check_output
from .evaluation import run_evaluation
from .llm import chat
app=FastAPI(title="Evaluated and Guardrailed AI Agent")
@app.get("/health")
def health(): return {"status":"ok"}
@app.post("/ask")
def ask(q:Query):
    ok,reason=check_input(q.question)
    if not ok: raise HTTPException(400,detail=reason)
    prompt=f"Context:\n{q.context}\nQuestion:\n{q.question}\nReturn a concise answer. Quote evidence when available and state uncertainty."
    answer=chat([{"role":"system","content":"Be safe, factual and transparent. Do not invent evidence."},{"role":"user","content":prompt}])
    valid,output_reason=check_output(answer,q.context)
    return {"answer":answer,"input_guardrail":reason,"output_guardrail":output_reason,
            "grounding_signal_passed":valid,"warning":"Lexical overlap is only a heuristic, not proof of factual correctness."}
@app.get("/evaluate")
def evaluate(): return run_evaluation()
