import flet as ft
from calculo.mapeamento import mapear_nome
from calculo.tabelaNumerologica import get_descricao_arcano

COLORS = {
    "btn_blue": "#64b5f6",
    "text_grey": "#9e9e9e",
    "border_grey": "#e0e0e0",
    "header_table": "#9e9e9e",
    "blue_highlight": "#4fc3f7",
    "purple_highlight": "#ce93d8",
    "sidebar_bg": "#080808",
    "text_white": "#FFFFFF",
    "match_bg": "#c8e6c9",
    "error_bg": "#d32f2f",
    "error_text": "#ffffff",
    "highlight_row": "#e8f5e9",
    "current_vib_header": "#4caf50",
    "current_vib_text": "#2e7d32",
    "success_bg": "#e8f5e9",
    "success_text": "#2e7d32",
    "warning_bg": "#ffebee",
    "warning_text": "#c62828"
}

# ... (Manter criar_campo_resultado, criar_tabela_resultado, exibir_mapa_visual, formatar_data IGUAIS) ...
def criar_campo_resultado(label, valor_inicial="", height=50, multiline=False, min_lines=1):
    return ft.TextField(label=label, value=str(valor_inicial), read_only=True, border_color=COLORS["border_grey"], label_style=ft.TextStyle(color="#757575", size=12), text_size=14, expand=True, height=height if not multiline else None, multiline=multiline, min_lines=min_lines, bgcolor="white")

def criar_tabela_resultado(titulo, colunas, linhas_dados):
    dt_columns = [ft.DataColumn(ft.Text(col, weight="bold", color="white")) for col in colunas]
    dt_rows = []
    if not linhas_dados: linhas_dados = [["-" for _ in colunas]]
    for linha in linhas_dados:
        cells = [ft.DataCell(ft.Text(str(dado), size=13, color="#333333")) for dado in linha]
        dt_rows.append(ft.DataRow(cells=cells))
    return ft.Column(spacing=5, controls=[ft.Container(content=ft.Text(titulo, size=16, color=COLORS["btn_blue"], weight="bold"), alignment=ft.alignment.center, padding=ft.padding.only(bottom=5, top=10)) if titulo else ft.Container(), ft.Container(border=ft.border.all(1, COLORS["border_grey"]), border_radius=5, bgcolor="white", content=ft.DataTable(columns=dt_columns, rows=dt_rows, heading_row_color=COLORS["header_table"], heading_row_height=40, data_row_min_height=40, column_spacing=20, expand=True, width=float("inf")))])

def exibir_mapa_visual(nome):
    if not nome: return ft.Container()
    dados = mapear_nome(nome)
    controles_visuais = []
    for item in dados:
        if item['letra'] == ' ':
            controles_visuais.append(ft.Container(width=20))
            continue
        cor_letra = COLORS["btn_blue"] if item['is_vogal'] else COLORS["text_grey"]
        coluna_letra = ft.Column(alignment="center", horizontal_alignment="center", spacing=0, controls=[ft.Text(item['letra'], size=24, color=cor_letra, weight="bold"), ft.Text(str(item['valor']), size=18, color=COLORS["text_grey"])])
        controles_visuais.append(coluna_letra)
    return ft.Row(controls=controles_visuais, wrap=True, alignment="center", run_spacing=10)

def formatar_data(e):
    valor = e.control.value
    apenas_numeros = "".join(filter(str.isdigit, valor))
    if len(apenas_numeros) > 8: apenas_numeros = apenas_numeros[:8]
    novo_valor = ""
    if len(apenas_numeros) > 0: novo_valor += apenas_numeros[:2]
    if len(apenas_numeros) > 2: novo_valor += "/" + apenas_numeros[2:4]
    if len(apenas_numeros) > 4: novo_valor += "/" + apenas_numeros[4:]
    e.control.value = novo_valor
    e.control.update()

def criar_tabela_harmonia_comparativa(dados_cliente, nome_cliente, base_cliente, dados_comp=None, nome_comp=None, base_comp=None):
    def _montar_tabela(titulo, dados, dados_comparacao=None):
        if not dados: return ft.Container()
        dt_columns = [ft.DataColumn(ft.Text("Tipo", weight="bold", color="white")), ft.DataColumn(ft.Text("Números", weight="bold", color="white"))]
        dt_rows = []
        categorias = ["Vibra com", "Atrai", "É oposto", "É passivo em relação a"]
        for cat in categorias:
            raw_numeros = dados.get(cat, [])
            numeros = [raw_numeros] if isinstance(raw_numeros, (int, str, float)) else raw_numeros
            raw_comp = dados_comparacao.get(cat, []) if dados_comparacao else []
            numeros_comp = [raw_comp] if isinstance(raw_comp, (int, str, float)) else raw_comp
            controles_numeros = []
            for num in numeros:
                match = num in numeros_comp
                controles_numeros.append(ft.Container(content=ft.Text(str(num), weight="bold" if match else "normal", size=14), bgcolor=COLORS["match_bg"] if match else None, padding=ft.padding.symmetric(horizontal=8, vertical=2), border_radius=4, alignment=ft.alignment.center))
            dt_rows.append(ft.DataRow(cells=[ft.DataCell(ft.Text(cat, size=13)), ft.DataCell(ft.Row(controls=controles_numeros, spacing=5))]))
        return ft.Column(spacing=5, expand=True, controls=[ft.Container(content=ft.Text(f"{titulo} (Base: {base_cliente})", weight="bold", color=COLORS["btn_blue"], size=14), alignment=ft.alignment.center, padding=ft.padding.only(bottom=5)), ft.Container(border=ft.border.all(1, COLORS["border_grey"]), border_radius=5, bgcolor="white", content=ft.DataTable(columns=dt_columns, rows=dt_rows, heading_row_color=COLORS["header_table"], heading_row_height=40, data_row_min_height=45, column_spacing=20, expand=True, width=float("inf")))])

    tabela_cliente = _montar_tabela(nome_cliente, dados_cliente, dados_comp)
    titulo_secao = ft.Container(content=ft.Text("Análise de Harmonia Conjugal", size=18, color=COLORS["btn_blue"], weight="bold"), alignment=ft.alignment.center, padding=ft.padding.symmetric(vertical=15))
    if dados_comp:
        tabela_companheiro = _montar_tabela(nome_comp, dados_comp, dados_cliente)
        return ft.Column(controls=[titulo_secao, ft.Row(controls=[ft.Container(content=tabela_cliente, expand=1), ft.Container(content=tabela_companheiro, expand=1)], alignment=ft.MainAxisAlignment.CENTER, vertical_alignment=ft.CrossAxisAlignment.START, spacing=20)])
    else:
        return ft.Column(controls=[titulo_secao, ft.Row(controls=[ft.Container(content=tabela_cliente, width=800)], alignment=ft.MainAxisAlignment.CENTER)])

def criar_piramide_visual(dados_piramide, destaques, interpretacoes):
    if not dados_piramide: return ft.Container()
    linhas_visuais = []
    for r_idx, linha in enumerate(dados_piramide):
        itens_linha = []
        tipo = linha['tipo']
        lista_valores = linha['dados']
        for c_idx, valor in enumerate(lista_valores):
            chave_coord = f"{r_idx}_{c_idx}"
            eh_negativo = chave_coord in destaques
            bg_color = COLORS["error_bg"] if eh_negativo else "white"
            text_color = COLORS["error_text"] if eh_negativo else (COLORS["btn_blue"] if tipo == 'letras' else "#333333")
            border_color = COLORS["error_bg"] if eh_negativo else COLORS["border_grey"]
            weight = "bold" if eh_negativo or tipo == 'letras' else "normal"
            box = ft.Container(content=ft.Text(str(valor), color=text_color, weight=weight, size=16), width=35, height=35, alignment=ft.alignment.center, bgcolor=bg_color, border=ft.border.all(1, border_color), border_radius=4)
            itens_linha.append(box)
        linhas_visuais.append(ft.Row(controls=itens_linha, alignment=ft.MainAxisAlignment.CENTER, spacing=2))
    coluna_piramide = ft.Column(controls=linhas_visuais, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2)
    itens_texto = []
    if interpretacoes:
        itens_texto.append(ft.Text("Sequências Negativas Encontradas:", weight="bold", color=COLORS["error_bg"], size=16))
        for seq, texto in interpretacoes.items():
            itens_texto.append(ft.Container(content=ft.Column([ft.Text(f"Sequência {seq}", weight="bold", color="#333333"), ft.Text(texto, size=13, color="#666666")]), padding=10, border=ft.border.all(1, COLORS["border_grey"]), border_radius=5, bgcolor="white", margin=ft.margin.only(bottom=10)))
    else:
        itens_texto.append(ft.Container(content=ft.Text("Nenhuma sequência negativa encontrada.", color="green", italic=True), padding=10, border=ft.border.all(1, "green"), border_radius=5, bgcolor="#e8f5e9"))
    coluna_resultados = ft.Column(controls=itens_texto, scroll="auto", width=400)
    return ft.Column(controls=[ft.Container(content=ft.Text("Pirâmide Invertida", size=18, color=COLORS["btn_blue"], weight="bold"), alignment=ft.alignment.center, width=float("inf"), padding=ft.padding.symmetric(vertical=20)), ft.Row(controls=[ft.Container(content=coluna_piramide, expand=True, alignment=ft.alignment.top_center), ft.VerticalDivider(width=1, color=COLORS["border_grey"]), ft.Container(content=coluna_resultados, padding=20, alignment=ft.alignment.top_left)], vertical_alignment=ft.CrossAxisAlignment.START, alignment=ft.MainAxisAlignment.CENTER)])

def criar_tabela_arcanos(dados_arcanos):
    if not dados_arcanos: return ft.Container()

    dt_columns = [
        ft.DataColumn(ft.Text("Arcano", weight="bold")),
        ft.DataColumn(ft.Text("Período", weight="bold")),
        ft.DataColumn(ft.Text("Idade", weight="bold")),
    ]
    
    dt_rows = []
    arcano_atual_info = None

    for item in dados_arcanos:
        eh_atual = item['is_atual']
        if eh_atual: arcano_atual_info = item
        
        bg_cell = COLORS["highlight_row"] if eh_atual else None
        cor_destaque = COLORS["current_vib_header"] if eh_atual else COLORS["error_bg"]
        
        celula_arcano = ft.Container(
            content=ft.Text(str(item['arcano']), color=cor_destaque, weight="bold"),
            border=ft.border.all(1, cor_destaque),
            border_radius=4,
            padding=5,
            width=40,
            alignment=ft.alignment.center,
            bgcolor="white" 
        )

        dt_rows.append(ft.DataRow(cells=[
            ft.DataCell(ft.Container(content=celula_arcano, bgcolor=bg_cell, padding=ft.padding.symmetric(horizontal=10, vertical=5), alignment=ft.alignment.center_left, expand=True)),
            ft.DataCell(ft.Container(content=ft.Text(f"{item['inicio']} a {item['fim']}", size=13), bgcolor=bg_cell, padding=10, alignment=ft.alignment.center_left, expand=True)),
            ft.DataCell(ft.Container(content=ft.Text(item['idade_txt'], size=13), bgcolor=bg_cell, padding=10, alignment=ft.alignment.center_left, expand=True)),
        ]))

    tabela_container = ft.Container(
        border=ft.border.all(1, COLORS["border_grey"]),
        border_radius=5,
        bgcolor="white",
        expand=True, 
        content=ft.Column([
            ft.DataTable(columns=dt_columns, rows=dt_rows, heading_row_color=COLORS["header_table"], column_spacing=20, data_row_min_height=55, width=float("inf"))
        ], scroll="auto", height=400)
    )

    # CARD COM IMAGEM
    card_atual = ft.Container()
    if arcano_atual_info:
        num_arcano = arcano_atual_info['arcano']
        info_texto = get_descricao_arcano(num_arcano)
        
        # Lógica da Imagem: Se tiver link, mostra a imagem; senão, mostra um ícone.
        imagem_src = info_texto.get("image", "")
        
        if imagem_src:
            conteudo_imagem = ft.Image(
                src=imagem_src,
                width=120,
                height=180,
                fit=ft.ImageFit.CONTAIN,
                error_content=ft.Icon(name="broken_image", size=50, color="grey") # Caso o link quebre
            )
        else:
            conteudo_imagem = ft.Icon(name="image", size=60, color="#bdbdbd")

        card_atual = ft.Container(
            width=350,
            border=ft.border.all(1, COLORS["current_vib_header"]),
            border_radius=5,
            bgcolor="white",
            content=ft.Column([
                ft.Container(
                    bgcolor=COLORS["current_vib_header"],
                    padding=15,
                    width=float("inf"),
                    content=ft.Text("VIBRAÇÃO DO PERÍODO ATUAL", color="white", weight="bold", size=14, text_align="center")
                ),
                ft.Container(
                    padding=20,
                    content=ft.Column([
                        # Container da Imagem
                        ft.Container(
                            height=180, 
                            width=120, 
                            bgcolor="white", # Fundo branco para a carta
                            alignment=ft.alignment.center,
                            content=conteudo_imagem,
                            margin=ft.margin.only(bottom=15)
                        ),
                        ft.Text(f"{info_texto['titulo']}", weight="bold", size=16, color=COLORS["current_vib_text"], text_align="center"),
                        ft.Container(height=10),
                        ft.Text(info_texto['descricao'], text_align="justify", size=13, color="#424242")
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
                )
            ], spacing=0)
        )

    return ft.Column(
        controls=[
            ft.Container(
                content=ft.Text("Previsões (Arcanos de Trânsito)", size=18, color=COLORS["btn_blue"], weight="bold"),
                alignment=ft.alignment.center,
                padding=ft.padding.only(top=20, bottom=10)
            ),
            ft.Row(
                controls=[tabela_container, card_atual],
                vertical_alignment=ft.CrossAxisAlignment.START,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=30
            )
        ]
    )
    
def criar_chip_validacao(label, status_ok, valor_texto=""):
    """Cria uma caixinha verde ou vermelha indicando status."""
    bg = COLORS["success_bg"] if status_ok else COLORS["warning_bg"]
    color = COLORS["success_text"] if status_ok else COLORS["warning_text"]
    icon = "check_circle" if status_ok else "cancel"
    
    return ft.Container(
        bgcolor=bg,
        padding=ft.padding.symmetric(horizontal=10, vertical=5),
        border_radius=15,
        content=ft.Row(
            spacing=5,
            tight=True, # Ajusta ao conteúdo
            controls=[
                ft.Icon(name=icon, color=color, size=16),
                ft.Text(f"{label}: {valor_texto if valor_texto else ('OK' if status_ok else 'Inválido')}", 
                       color=color, size=12, weight="bold")
            ]
        )
    )