def calcular_estatisticas(df):
    if df.empty: return "Sem dados disponíveis."
    media = df["idade"].mean()
    cidades = df["cidade"].value_counts()
    validos = df["email"].apply(lambda x: bool(__import__("re").match(r"^[^@]+@[^@]+\.[^@]+$", x))).sum()
    perc = (validos / len(df) * 100) if len(df) else 0
    return f"TOTAL CLIENTES: {len(df)}\nIDADE MÉDIA: {media:.1f} anos\nEMAILS VÁLIDOS: {perc:.1f}%\n\nPOR CIDADE:\n{cidades}"
def gerar_relatorio_texto(df, f):
    with open(f, "w", encoding="utf-8") as file:
        file.write(calcular_estatisticas(df))
