import re
def validar_dados(d):
    if not all(k in d for k in ["nome","email","idade","cidade","nif"]): return False
    if not d["nome"].strip() or not d["cidade"].strip(): return False
    if not re.match(r"^[^@]+@[^@]+\.[^@]+$", d["email"]): return False
    try: idade = int(d["idade"]); return 0 < idade <= 120
    except: return False
    return len(d["nif"]) == 9 and d["nif"].isdigit()
