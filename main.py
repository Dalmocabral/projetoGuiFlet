import warnings
warnings.filterwarnings("ignore") 

import flet as ft

# --- IMPORTAÇÃO DOS COMPONENTES VISUAIS ---
# Certifique-se de que components.py está na mesma pasta
from components import (
    criar_campo_resultado, 
    criar_tabela_resultado, 
    exibir_mapa_visual, 
    formatar_data,
    criar_tabela_harmonia_comparativa,
    criar_piramide_visual,
    criar_tabela_arcanos,
    COLORS # Importando as cores
)

# --- IMPORTAÇÃO DOS CÁLCULOS ---
from calculo.mapeamento import mapear_nome
from calculo.motivacao import calcular_motivacao 
from calculo.impressao import calcular_impressao
from calculo.expressao import calcular_expressao
from calculo.destino import calcular_destino
from calculo.missao import calcular_missao
from calculo.dividas import calcular_dividas_carmicas
from calculo.licoes import calcular_licoes_carmicas
from calculo.tendencias import calcular_tendencias_ocultas
from calculo.ano_pessoal import calcular_ano_pessoal
from calculo.dia_pessoal import calcular_dia_pessoal
from calculo.mes_pessoal import calcular_previsao_meses, calcular_mes_pessoal_unico
from calculo.subconsciente import calcular_subconsciente
from calculo.harmonico import calcular_numero_harmonico
from calculo.dias_favoraveis import calcular_dias_favoraveis
from calculo.cores import calcular_cores_favoraveis
from calculo.ciclos_vida import calcular_ciclo_vida
from calculo.desafios import calcular_desafios
from calculo.momentos import calcular_momentos_decisivos
from calculo.harmonia import calcular_harmonia, reduzir_para_base_harmonia
from calculo.arcanos import calcular_arcanos_transito
from calculo.piramide import gerar_piramide, encontrar_sequencias, obter_arcano_piramide
from calculo.tabelaNumerologica import get_descricao_arcano

def main(page: ft.Page):
    page.title = "Numeris - Sistema de Numerologia"
    page.padding = 0
    page.theme_mode = "light" 
    
    # --- VARIÁVEIS GLOBAIS DE CAMPOS (Para acesso entre funções) ---
    # Definimos aqui para que o modal de Nome Social possa atualizar este campo específico
    res_nome_social = criar_campo_resultado("Nome Social", "")
    
    # --- ÁREA DE CONTEÚDO PRINCIPAL ---
    container_tela_principal = ft.Column(
        alignment="center", 
        horizontal_alignment="center", 
        expand=True,
        scroll="auto",
        controls=[
            ft.Column(
                alignment="center",
                horizontal_alignment="center",
                controls=[
                    ft.Row(alignment="center", controls=[
                        ft.Icon(name="psychology", color=COLORS["btn_blue"], size=55), 
                        ft.Text(" Numeris", size=60, color=COLORS["btn_blue"], weight="normal")
                    ]),
                    ft.Container(height=10),
                    ft.Text("Seja bem-vindo ao Sistema de Numerologia Cabalística!", size=28, color=COLORS["btn_blue"]),
                    ft.Text("Insira seus dados no menu ao lado para começar.", size=16, color="#9e9e9e")
                ]
            )
        ]
    )
    
    # --- MODAL NOME SOCIAL ---
    def abrir_modal_nome_social(e):
        
        container_piramide_preview = ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2)
        container_arcano_card = ft.Container()
        
        txt_nome_social = ft.TextField(
            label="Digite o nome social", 
            autofocus=True,
            border_color=COLORS["blue_highlight"], # Cor visível no escuro
            color="white", # Texto branco para fundo escuro
            label_style=ft.TextStyle(color="#9e9e9e"), # Label clara
            text_size=16
        )

        def atualizar_preview(e):
            nome = txt_nome_social.value
            
            if not nome:
                container_piramide_preview.controls.clear()
                container_arcano_card.content = None
                container_arcano_card.update()
                container_piramide_preview.update()
                return

            # 1. Gera Pirâmide
            dados_piramide = gerar_piramide(nome)
            destaques, _ = encontrar_sequencias(dados_piramide)
            
            # 2. Desenha Pirâmide (Adaptada para fundo escuro)
            linhas_visuais = []
            for r_idx, linha in enumerate(dados_piramide):
                itens_linha = []
                tipo = linha['tipo']
                lista_valores = linha['dados']
                
                for c_idx, valor in enumerate(lista_valores):
                    chave_coord = f"{r_idx}_{c_idx}"
                    eh_negativo = chave_coord in destaques
                    eh_ponta = (r_idx == len(dados_piramide) - 1) and (len(lista_valores) == 1)

                    if eh_negativo:
                        bg = "#d32f2f" # Vermelho
                        color = "white"
                    elif eh_ponta:
                        bg = "#4caf50" # Verde
                        color = "white"
                    elif tipo == 'letras':
                        bg = "#e3f2fd" # Azul claro
                        color = COLORS["btn_blue"]
                    else:
                        bg = "transparent"
                        color = "white" # Branco para contrastar com fundo escuro do modal
                    
                    box = ft.Container(
                        content=ft.Text(str(valor), color=color, weight="bold", size=14),
                        width=30, height=30, 
                        alignment=ft.alignment.center,
                        bgcolor=bg,
                        border_radius=4,
                        # Borda branca sutil para números normais no fundo escuro
                        border=ft.border.all(1, bg if (eh_negativo or eh_ponta or tipo=='letras') else "#555555")
                    )
                    itens_linha.append(box)
                
                linhas_visuais.append(ft.Row(controls=itens_linha, alignment=ft.MainAxisAlignment.CENTER, spacing=2))
            
            container_piramide_preview.controls = linhas_visuais
            container_piramide_preview.update()

            # 3. Card do Arcano
            val_arcano = obter_arcano_piramide(dados_piramide)
            
            if val_arcano:
                try:
                    num_arcano = int(val_arcano)
                    info = get_descricao_arcano(num_arcano)
                    
                    container_arcano_card.content = ft.Container(
                        width=350,
                        bgcolor="#81c784", 
                        border_radius=8,
                        padding=0,
                        content=ft.Column([
                            # Conteúdo Interno
                            ft.Container(
                                padding=20,
                                content=ft.Column([
                                    # Imagem
                                    ft.Container(
                                        bgcolor="white",
                                        width=120, height=180,
                                        alignment=ft.alignment.center,
                                        border_radius=8,
                                        content=ft.Image(
                                            src=info.get("image", ""), 
                                            fit=ft.ImageFit.CONTAIN,
                                            error_content=ft.Icon(name="image", size=40, color="grey")
                                        ) if info.get("image") else ft.Icon(name="image", size=40, color="grey"),
                                        margin=ft.margin.only(bottom=15)
                                    ),
                                    # Título
                                    ft.Text(f"{info.get('titulo', '')}", color="#1b5e20", weight="bold", size=16, text_align="center"),
                                    ft.Container(height=10),
                                    # Descrição - CORREÇÃO: Sem altura fixa, texto completo
                                    ft.Text(info.get("descricao", ""), color="white", size=13, text_align="justify")
                                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
                            ),
                            # Rodapé Verde Escuro
                            ft.Container(
                                bgcolor="#4caf50", 
                                padding=15, 
                                width=float("inf"),
                                border_radius=ft.border_radius.only(bottom_left=8, bottom_right=8),
                                alignment=ft.alignment.center,
                                content=ft.Text("Este será o seu Arcano pessoal com este nome social", color="white", size=12, weight="bold")
                            )
                        ], spacing=0)
                    )
                except ValueError:
                    container_arcano_card.content = ft.Container()
            
            container_arcano_card.update()

        txt_nome_social.on_change = atualizar_preview

        def salvar_nome(e):
            if txt_nome_social.value:
                # Atualiza o campo de resultado na tela principal
                res_nome_social.value = txt_nome_social.value
                res_nome_social.update()
                
                page.snack_bar = ft.SnackBar(ft.Text(f"Nome social salvo!"))
                page.snack_bar.open = True
                
                page.close(dlg_social)
                page.update()

        dlg_social = ft.AlertDialog(
            title=ft.Text("Criar Nome Social", color="white"), # Título branco
            bgcolor="#333333", # Fundo ESCURO conforme pedido
            # Tamanho grande
            content=ft.Container(
                width=1000, height=600,
                padding=10,
                content=ft.Column([
                    txt_nome_social,
                    ft.Divider(height=20, color="transparent"),
                    
                    ft.Row([
                        # Esquerda: Pirâmide
                        ft.Container(
                            content=ft.Column([container_piramide_preview], scroll="auto"),
                            expand=True,
                            alignment=ft.alignment.top_center,
                            height=500
                        ),
                        # Direita: Card Fixo
                        container_arcano_card
                    ], expand=True, alignment=ft.MainAxisAlignment.START, vertical_alignment=ft.CrossAxisAlignment.START)
                ])
            ),
            actions=[
                ft.TextButton("CANCELAR", on_click=lambda e: page.close(dlg_social), style=ft.ButtonStyle(color="grey")),
                ft.ElevatedButton("SALVAR NOME SOCIAL", bgcolor=COLORS["btn_blue"], color="white", on_click=salvar_nome)
            ]
        )
        page.open(dlg_social)

    # --- LÓGICA DO MODAL ---
    def abrir_modal_mapa(e):
        
        nome_field = ft.TextField(label="Nome Completo", border_color=COLORS["blue_highlight"], text_size=14, height=50)
        nasc_field = ft.TextField(label="Data de Nascimento", border_color=COLORS["blue_highlight"], text_size=14, height=50, icon="calendar_month", keyboard_type="number", on_change=formatar_data)
        
        nome_comp_field = ft.TextField(label="Nome do Companheiro(a)", border_color=COLORS["purple_highlight"], text_size=14, height=50)
        nasc_comp_field = ft.TextField(label="Data Nasc. Companheiro", border_color=COLORS["purple_highlight"], text_size=14, height=50, icon="calendar_month", keyboard_type="number", on_change=formatar_data)

        meses_dropdown = ft.Dropdown(label="Mês", expand=True, border_color="grey", options=[ft.dropdown.Option(str(i)) for i in range(1, 13)])
        dias_dropdown = ft.Dropdown(label="Dia", expand=True, border_color="grey", options=[ft.dropdown.Option(str(i)) for i in range(1, 32)])

        # --- AÇÃO DO BOTÃO CALCULAR ---
        def btn_calcular_click(e):
            nome_digitado = nome_field.value
            data_nasc_digitada = nasc_field.value
            nome_companheiro = nome_comp_field.value
            nasc_companheiro = nasc_comp_field.value
            
            mes_selecionado = meses_dropdown.value
            dia_selecionado = dias_dropdown.value
            
            if not nome_digitado: return 
            
            # 1. VISUAL
            visual_mapa = exibir_mapa_visual(nome_digitado)   
            
            # 2. CÁLCULOS GERAIS
            val_motivacao = calcular_motivacao(nome_digitado)  
            val_impressao = calcular_impressao(nome_digitado)  
            val_expressao = calcular_expressao(nome_digitado) 
            val_destino = calcular_destino(data_nasc_digitada) 
            val_missao = calcular_missao(val_destino, val_expressao) 
            val_dividas = calcular_dividas_carmicas(data_nasc_digitada, val_expressao, val_destino, val_motivacao)
            val_licoes = calcular_licoes_carmicas(nome_digitado)
            val_tendencias = calcular_tendencias_ocultas(nome_digitado)
            val_ano_pessoal = calcular_ano_pessoal(data_nasc_digitada)
            val_arcanos = calcular_arcanos_transito(nome_digitado, data_nasc_digitada)
            
            texto_meses_pessoais = calcular_previsao_meses(data_nasc_digitada)
            val_dia_pessoal_hoje = calcular_dia_pessoal(data_nasc_digitada)
            
            val_dia_interesse = ""
            if dia_selecionado and mes_selecionado:
                val_dia_interesse = calcular_dia_pessoal(data_nasc_digitada, mes_selecionado, dia_selecionado)
            
            val_mes_interesse = ""
            if mes_selecionado:
                val_mes_interesse = calcular_mes_pessoal_unico(data_nasc_digitada, mes_selecionado)

            val_subconsciente = calcular_subconsciente(val_licoes)
            val_harmonico = calcular_numero_harmonico(data_nasc_digitada)
            val_dias_favoraveis = calcular_dias_favoraveis(data_nasc_digitada)
            val_cores = calcular_cores_favoraveis(val_expressao)       
            
            val_ciclos_vida = calcular_ciclo_vida(data_nasc_digitada, val_destino)
            val_desafios = calcular_desafios(data_nasc_digitada, val_ciclos_vida)
            val_momentos = calcular_momentos_decisivos(data_nasc_digitada, val_destino)

            # --- CÁLCULO HARMONIA ---
            dados_harmonia_cliente = calcular_harmonia(val_missao)
            base_harmonia_cliente = reduzir_para_base_harmonia(val_missao)

            dados_harmonia_comp = None
            base_harmonia_comp = None
            
            if nome_companheiro and nasc_companheiro:
                exp_comp = calcular_expressao(nome_companheiro)
                dest_comp = calcular_destino(nasc_companheiro)
                missao_comp = calcular_missao(dest_comp, exp_comp)
                
                dados_harmonia_comp = calcular_harmonia(missao_comp)
                base_harmonia_comp = reduzir_para_base_harmonia(missao_comp)

            # --- CÁLCULO PIRÂMIDE ---
            dados_piramide = gerar_piramide(nome_digitado)
            destaques_piramide, interpretacoes_piramide = encontrar_sequencias(dados_piramide)
            val_arcano_pessoal = obter_arcano_piramide(dados_piramide)
           

            # --- MONTAGEM DA UI ---
            linha_1 = ft.Row(controls=[
                criar_campo_resultado("Motivação", val_motivacao), 
                criar_campo_resultado("Impressão", val_impressao),   
                criar_campo_resultado("Expressão", val_expressao),
                criar_campo_resultado("Data Nascimento", data_nasc_digitada),
            ])
            linha_2 = ft.Row(controls=[
                criar_campo_resultado("Número de Destino", val_destino),
                criar_campo_resultado("Missão", val_missao),
                criar_campo_resultado("Dívidas Cármicas", val_dividas), 
            ])
            linha_3 = ft.Row(controls=[
                criar_campo_resultado("Lições Cármicas", val_licoes),
                criar_campo_resultado("Tendências Ocultas", val_tendencias),
                criar_campo_resultado("Ano Pessoal", val_ano_pessoal),
                criar_campo_resultado("Dia Pessoal (Hoje)", val_dia_pessoal_hoje),                
                criar_campo_resultado("Dia de Interesse", val_dia_interesse),
                criar_campo_resultado("Mês de Interesse", val_mes_interesse),
            ])
            linha_4 = ft.Row(controls=[
                criar_campo_resultado("Subconsciente", val_subconsciente),
                criar_campo_resultado("Número Harmônico", val_harmonico),
            ])
            linha_5 = ft.Row(controls=[
                criar_campo_resultado("Dias do Mês Favoráveis", val_dias_favoraveis)
            ])
            linha_meses = ft.Row(controls=[
                criar_campo_resultado("Meses Pessoais", texto_meses_pessoais, multiline=True, min_lines=8)
            ])
            linha_final = ft.Row(controls=[
                criar_campo_resultado("Cores Favoráveis", val_cores),
                res_nome_social, # <-- CAMPO ATUALIZADO PELO MODAL NOME SOCIAL
                criar_campo_resultado("Arcano Taro", ""),
                criar_campo_resultado("Arcano Cabalística", val_arcano_pessoal)
            ])

            tabela_ciclos = criar_tabela_resultado("Ciclo de Vida", ["Ciclo", "Idade", "Período", "Energia"], val_ciclos_vida)
            tabela_desafios = criar_tabela_resultado("Desafios", ["Desafio", "Valor", "Período"], val_desafios)
            tabela_momentos = criar_tabela_resultado("Momentos Decisivos", ["Energia", "Idade", "Período"], val_momentos)
            
            linha_ciclos_desafios = ft.Row(
                controls=[
                    ft.Container(content=tabela_ciclos, expand=True),
                    ft.Container(content=tabela_desafios, expand=True)
                ],
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.START
            )

            # COMPONENTE HARMONIA
            tabela_harmonia_final = criar_tabela_harmonia_comparativa(
                dados_cliente=dados_harmonia_cliente,
                nome_cliente=nome_digitado,
                base_cliente=base_harmonia_cliente,
                dados_comp=dados_harmonia_comp,
                nome_comp=nome_companheiro,
                base_comp=base_harmonia_comp
            )

            # COMPONENTE PIRÂMIDE
            componente_piramide = criar_piramide_visual(dados_piramide, destaques_piramide, interpretacoes_piramide)
            layout_arcanos = criar_tabela_arcanos(val_arcanos)
            # ATUALIZAR TELA
            container_tela_principal.controls.clear()
            container_tela_principal.alignment = ft.MainAxisAlignment.START 
            
            container_tela_principal.controls.extend([
                ft.Container(height=20),
                visual_mapa, 
                ft.Divider(height=40, color="transparent"),
                ft.Container(
                    padding=ft.padding.symmetric(horizontal=40),
                    content=ft.Column(
                        spacing=20, 
                        controls=[
                            linha_1, linha_2, linha_3, linha_4, linha_5,
                            ft.Divider(height=10, color="transparent"),
                            linha_meses,
                            linha_final,
                            ft.Divider(height=20, color="transparent"),
                            linha_ciclos_desafios,
                            ft.Divider(height=10, color="transparent"),
                            tabela_momentos,
                            ft.Divider(height=10, color="transparent"),
                            tabela_harmonia_final,
                            ft.Divider(height=20, color="transparent"),
                            # Pirâmide no final
                            componente_piramide,
                           
                            ft.Divider(height=20, color="transparent"),
                            layout_arcanos,
                        ]
                    )
                ),
                ft.Container(height=50)
            ])
            
            page.close(dlg_modal)
            page.update()

        dlg_modal = ft.AlertDialog(
            title=ft.Text("Criar Novo Mapa", size=20, weight="bold"),
            modal=True,
            content=ft.Container(
                width=450, padding=10,
                content=ft.Column(
                    tight=True, scroll="auto", spacing=15,
                    controls=[
                        ft.Column(spacing=10, controls=[ft.Text("DADOS DO CLIENTE", color=COLORS["blue_highlight"], weight="bold"), nome_field, nasc_field]),
                        ft.Divider(color="transparent"),
                        ft.Column(spacing=10, controls=[ft.Text("DADOS DO COMPANHEIRO (OPCIONAL)", color=COLORS["purple_highlight"], weight="bold"), nome_comp_field, nasc_comp_field]),
                        ft.Divider(color="transparent"),
                        ft.Column(spacing=10, controls=[ft.Text("PREVISÃO", color="grey", weight="bold"), ft.Row(controls=[meses_dropdown, dias_dropdown])])
                    ]
                )
            ),
            actions=[
                ft.TextButton("CANCELAR", on_click=lambda e: page.close(dlg_modal), style=ft.ButtonStyle(color="grey")),
                ft.ElevatedButton("CALCULAR MAPA", bgcolor=COLORS["btn_blue"], color="white", 
                                  style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5)), 
                                  on_click=btn_calcular_click)
            ],
            actions_alignment="end"
        )
        page.open(dlg_modal)

    # --- SIDEBAR (CORRIGIDO) ---
    def create_menu_item(icon_name, text, func_click=None):
        return ft.Container(
            content=ft.Row(
                controls=[
                    # CORREÇÃO AQUI: Usando COLORS[...]
                    ft.Icon(name=icon_name, color=COLORS["text_white"], size=18), 
                    ft.Text(value=text, color=COLORS["text_white"], size=14, weight="w400")
                ], 
                spacing=15
            ),
            padding=ft.padding.symmetric(vertical=15, horizontal=20),
            ink=True,
            on_click=func_click if func_click else lambda e: print(f"Clicou em {text}"),
            border_radius=ft.border_radius.all(5)
        )

    # CORREÇÃO AQUI TAMBÉM:
    sidebar = ft.Container(
        width=260, bgcolor=COLORS["sidebar_bg"], 
        content=ft.Column(controls=[
            ft.Container(padding=ft.padding.symmetric(vertical=30), alignment=ft.alignment.center, content=ft.Column(horizontal_alignment="center", spacing=5, controls=[ft.Icon(name="psychology", color=COLORS["btn_blue"], size=40), ft.Text("Numeris", color=COLORS["btn_blue"], size=20, weight="bold")])),
            ft.Divider(color="#333333", thickness=1), ft.Container(height=10),
            create_menu_item("add", "Calcular Mapa", func_click=abrir_modal_mapa),
            create_menu_item("person_add", "Criar Nome Social", func_click=abrir_modal_nome_social), 
            create_menu_item("edit", "Assinatura do Poder"), 
            create_menu_item("picture_as_pdf", "Gerar PDF"),
            ft.Container(expand=True), ft.Divider(color="#333333", thickness=1),
            ft.Container(padding=20, content=ft.Row(controls=[ft.Icon(name="wb_sunny_outlined", color=COLORS["text_white"], size=20), ft.Text("Modo Claro", color=COLORS["text_white"], size=14)]))
        ])
    )

    main_content_area = ft.Container(expand=True, bgcolor="white", alignment=ft.alignment.center, content=container_tela_principal)
    page.add(ft.Row(controls=[sidebar, main_content_area], expand=True, spacing=0))

ft.app(target=main)