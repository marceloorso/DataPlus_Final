import csv, json
def exportar_csv(d, f):
    with open(f, "w", newline="", encoding="utf-8") as file:
        w = csv.DictWriter(file, fieldnames=["nome","email","idade","cidade","nif"])
        w.writeheader(); w.writerows(d)
def exportar_json(d, f):
    with open(f, "w", encoding="utf-8") as file:
        json.dump(d, file, indent=4, ensure_ascii=False)
