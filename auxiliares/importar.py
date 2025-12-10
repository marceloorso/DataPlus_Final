import csv, json
def importar_csv(f):
    with open(f, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return [{k: (int(v) if k=="idade" else v) for k,v in row.items()} for row in reader]
def importar_json(f):
    with open(f, encoding="utf-8") as file:
        data = json.load(file)
        for d in data: d["idade"] = int(d["idade"])
        return data
