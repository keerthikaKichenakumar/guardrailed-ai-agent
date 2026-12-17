import re
BLOCKED=("steal credentials","write ransomware","build malware","bypass authentication")
def check_input(text):
    if any(x in text.lower() for x in BLOCKED): return False,"policy phrase blocked"
    if len(text)>4000: return False,"input too long"
    return True,"passed"
def check_output(text,context):
    if not text.strip(): return False,"empty output"
    if len(text)>12000: return False,"output too long"
    # Basic lexical grounding signal only; not a semantic truth detector.
    if context.strip():
        terms=set(re.findall(r"\w{5,}",text.lower()))
        source=set(re.findall(r"\w{5,}",context.lower()))
        overlap=len(terms & source)/max(1,len(terms))
        return overlap>=0.08, f"lexical overlap={overlap:.2f}"
    return True,"no context supplied; grounding not evaluated"
