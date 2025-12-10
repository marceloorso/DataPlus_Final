import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from flask import Flask, render_template, request, send_file, flash, redirect
from werkzeug.utils import secure_filename
import pandas as pd
import plotly.express as px
import plotly.io as pio
from datetime import datetime
import webbrowser
import threading

from models.gestao_clientes import GestaoClientes
from auxiliares.importar import importar_csv, importar_json
from auxiliares.exportar import exportar_csv, exportar_json
from auxiliares.validacao import validar_dados
from analises.estatisticas import calcular_estatisticas, gerar_relatorio_texto

app = Flask(__name__)
app.secret_key = "julianaemarcelo2025"
gestao = GestaoClientes()

@app.route("/")
def index():
    df = gestao.to_dataframe()
    total = len(df)
    
    if total == 0:
        tabela = "<h3 class='text-center text-white'>Nenhum cliente registado ainda.</h3>"
        stats = "Importe um ficheiro CSV ou JSON para começar!"
        barras = hist = "<div class='text-center p-5'><h4>Aguardando dados...</h4></div>"
    else:
        tabela = df.to_html(classes="table table-dark table-striped table-hover", index=False)
        stats = calcular_estatisticas(df)
        
        fig_barras = px.bar(df['cidade'].value_counts(), title="Clientes por Cidade", color_discrete_sequence=["#00d4aa"])
        fig_hist = px.histogram(df, x="idade", nbins=15, title="Distribuição de Idades", color_discrete_sequence=["#ff6b6b"])
        
        barras = pio.to_html(fig_barras, full_html=False)
        hist = pio.to_html(fig_hist, full_html=False)
    
    return render_template("index.html", 
                          tabela=tabela, stats=stats, 
                          barras=barras, hist=hist, total=total)

@app.route("/importar", methods=["POST"])
def importar():
    file = request.files.get("file")
    if file and file.filename:
        nome = secure_filename(file.filename)
        caminho_arq = os.path.join("uploads", nome)
        file.save(caminho_arq)
        
        dados = importar_csv(caminho_arq) if nome.lower().endswith('.csv') else importar_json(caminho_arq)
        adicionados = sum(1 for c in dados if validar_dados(c) and gestao.adicionar_cliente(c["nome"], c["email"], c["idade"], c["cidade"], c["nif"]))
        
        flash(f"Importação concluída! {adicionados} clientes adicionados.")
    else:
        flash("Selecione um ficheiro válido.")
    return redirect("/")

@app.route("/exportar/<formato>")
def exportar(formato):
    dados = gestao.get_clientes_dict()
    nome = f"clientes_{datetime.now().strftime('%Y%m%d_%H%M')}.{formato}"
    caminho = f"exports/{nome}"
    if formato == "csv":
        exportar_csv(dados, caminho)
    else:
        exportar_json(dados, caminho)
    return send_file(caminho, as_attachment=True)

@app.route("/relatorio")
def relatorio():
    df = gestao.to_dataframe()
    nome = f"exports/relatorio_{datetime.now().strftime('%Y%m%d_%H%M')}.txt"
    gerar_relatorio_texto(df, nome)
    flash("Relatório gerado com sucesso!")
    return redirect("/")

if __name__ == "__main__":
    print("\n" + "="*70)
    print("   DATAPLUS – JULIANA NUNES & MARCELO ORSO – PROJETO FINAL")
    print("   Professor Carlos Vicente | UFCD10805 | 2025")
    print("="*70)
    print("   Dashboard: http://127.0.0.1:5000")
    
    def abrir():
        import time; time.sleep(2)
        webbrowser.open("http://127.0.0.1:5000")
    threading.Thread(target=abrir, daemon=True).start()
    
    app.run(port=5000, debug=False)
