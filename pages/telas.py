import streamlit as st
from db.executa import executar_importacao
from db.db import (
    buscar_filiais,
    buscar_grupfili,
    insere_primeira_data,
    busca_data_inicial_atu,
    retorna_nome_usuario,
)
from datetime import date
import time


def tela_principal():
    st.title("📊 Atualização Tabela DRO BI")
    usuario_logado = st.session_state.usuario
    codigo_usuario, nome_usuario = retorna_nome_usuario(usuario_logado)
    st.write(f"👋 Bem-vindo, {nome_usuario}!")

    # ✅ INICIALIZAÇÃO - VERIFIQUE SE ESTÁ SENDO EXECUTADA
    if "show_modal_filial" not in st.session_state:
        st.session_state.show_modal_filial = False
    if "show_modal_grupo" not in st.session_state:
        st.session_state.show_modal_grupo = False
    if "filial_selecionada" not in st.session_state:
        st.session_state.filial_selecionada = {"codigo": "", "nome": ""}
    if "grupo_selecionado" not in st.session_state:
        st.session_state.grupo_selecionado = {"cdgrupfili": "", "nmgrupfili": ""}
    # if "data_inicial" not in st.session_state:
    #     st.session_state.data_inicial = ""

    # Abas para organizar
    (tab1,) = st.tabs(["Atualização Manual"])

    with tab1:
        # st.header("Importar")

        with st.container():
            st.subheader("Atualização Diária")
            # Busca Data
            data_banco, data_ini_manual, data_fin_manual = busca_data_inicial_atu()
            hoje = date.today()
            data_padrao = date(hoje.year, hoje.month - 1, 1)

            mensagem_placeholder = st.empty()
            inativo = bool(data_banco)

            # ✅ TENTE ESTES VALORES DE MARGEM
            linha_data_col1, linha_data_col2 = st.columns([3, 1])  # Mesmo padrão

        with linha_data_col1:
            data_ini_atu = st.date_input(
                "data_incremental_input",
                value=data_banco if data_banco else data_padrao,
                key="data_incremental",
                disabled=inativo,
                format="DD/MM/YYYY",
                label_visibility="collapsed",
            )

        with linha_data_col2:
            # ✅ BOTÃO COM MESMO COMPORTAMENTO
            if st.button(
                "Gravar Data",
                key="btn_gravar_data",
                use_container_width=True,
                disabled=inativo,
            ):
                data_valida = data_ini_atu and data_ini_atu >= date.today()
                if data_valida:
                    insere_primeira_data(data_ini_atu, codigo_usuario)
                    mensagem_placeholder.success("✅ Data configurada!")
                    time.sleep(2)
                    st.rerun()
                else:
                    mensagem_placeholder.info("📅 Data deve ser futura")
                    time.sleep(2)
                    st.rerun()

        if data_ini_atu == data_padrao:
            st.caption("⚪ Data não configurada")
        # Parâmetros Obrigatórios (editáveis)
        with st.container():
            st.subheader("Parâmetros Obrigatórios")
            data_ini_padr = date(hoje.year, hoje.month - 1, 1)  # data inicial padrão
            data_fin_padr = date(hoje.year, hoje.month - 1, 28)  # data final padrão

            data_inicial = st.date_input(
                "Data Inicial",
                value=data_ini_manual if data_ini_manual else data_ini_padr,
                key="data_inicial_obrigatoria",
                format="DD/MM/YYYY",
            )
            data_final = st.date_input(
                "Data Final",
                value=data_fin_manual if data_fin_manual else data_fin_padr,
                key="data_final_obrigatoria",
                format="DD/MM/YYYY",
            )

        # Parâmetros Opcionais
        with st.container():
            st.subheader("Parâmetros Opcionais")
            st.text("Filial")

            filial_col1, filial_col2 = st.columns([3, 1])
            with filial_col1:
                # ✅ ABORDAGEM ALTERNATIVA: Force a renderização condicional
                current_filial = st.session_state.filial_selecionada["nome"]

                if current_filial:
                    # Se tem valor, mostra o campo com o valor
                    nome_filial = st.text_input(
                        "Nome da Filial",
                        value=current_filial,
                        disabled=True,
                        label_visibility="collapsed",
                        key="nome_filial_populated",
                    )
                else:
                    # Se não tem valor, mostra campo vazio
                    nome_filial = st.text_input(
                        "Nome da Filial",
                        value="",
                        disabled=True,
                        label_visibility="collapsed",
                        key="nome_filial_empty",
                    )
            with filial_col2:
                if st.button(
                    "Pesquisar", key="btn_pesquisar_filial", use_container_width=True
                ):
                    st.session_state.show_modal_filial = True

        # Agrupamento de Unidades
        st.subheader("Agrupamento de Unidades")
        st.text("Grupo")

        grupo_col1, grupo_col2 = st.columns([3, 1])
        with grupo_col1:
            grupo = st.text_input(
                "Grupo",
                value=st.session_state.grupo_selecionado[
                    "nmgrupfili"
                ],  # ✅ ACESSO DIRETO
                disabled=True,
                label_visibility="collapsed",
                key="grupo_display",  # ✅ KEY ÚNICA E DESCRITIVA
            )
        with grupo_col2:
            if st.button(
                "Pesquisar", key="btn_pesquisar_grupo", use_container_width=True
            ):
                st.session_state.show_modal_grupo = True

        # Botão Importar
        if st.button(
            "🚀 Executar",
            type="primary",
            use_container_width=True,
            key="btn_importar_principal",
        ):
            if inativo:
                codigo_filial = st.session_state.filial_selecionada["codigo"]
                codigo_grupo = st.session_state.grupo_selecionado["cdgrupfili"]

                data_inicial = data_inicial.strftime("%d/%m/%Y")
                data_final = data_final.strftime("%d/%m/%Y")
                # print(
                #     f"Filial: {codigo_filial} - Grupo: {codigo_grupo} - {data_inicial} - {data_final}"
                # )
                if codigo_filial or codigo_grupo:
                    executar_importacao(
                        data_inicial,
                        data_final,
                        codigo_filial,
                        codigo_grupo,
                        codigo_usuario,
                        nome_usuario,
                        "N",
                    )
                else:
                    st.error("Filial ou Grupo deve ser informado")
            else:
                st.error("Data de atualização diária deve estar cadastrada")

    # 🔥 MODAL FILIAL - VERSÃO SIMPLIFICADA E GARANTIDA
    if st.session_state.show_modal_filial:
        with st.container():
            st.markdown("---")
            st.subheader("🔍 Pesquisar Filial")

            filiais = buscar_filiais()

            for filial in filiais:
                col_btn, col_info = st.columns([1, 4])
                with col_btn:
                    # ✅ CORREÇÃO: Botão que atualiza e fecha imediatamente
                    if st.button("Selecionar", key=f"sel_filial_{filial['codigo']}"):
                        st.session_state.filial_selecionada = filial
                        st.session_state.show_modal_filial = False
                        st.rerun()  # ✅ FORÇA ATUALIZAÇÃO IMEDIATA
                with col_info:
                    st.write(f"**{filial['codigo']}** - {filial['nome']}")

            if st.button("❌ Fechar", key="btn_fechar_filial"):
                st.session_state.show_modal_filial = False
                st.rerun()  # ✅ FORÇA ATUALIZAÇÃO IMEDIATA
            st.markdown("---")

    # 🔥 MODAL GRUPO
    if st.session_state.show_modal_grupo:
        with st.container():
            st.markdown("---")
            st.subheader("🔍 Pesquisar Grupo")

            grupos = buscar_grupfili()

            for grupo_item in grupos:
                col_btn, col_info = st.columns([1, 4])
                with col_btn:
                    if st.button(
                        "Selecionar", key=f"sel_grupo_{grupo_item['cdgrupfili']}"
                    ):
                        st.session_state.grupo_selecionado = grupo_item
                        st.session_state.show_modal_grupo = False
                        st.rerun()  # FORÇA ATUALIZAÇÃO IMEDIATA
                with col_info:
                    st.write(
                        f"**{grupo_item['cdgrupfili']}** - {grupo_item['nmgrupfili']}"
                    )

            if st.button("❌ Fechar", key="btn_fechar_grupo"):
                st.session_state.show_modal_grupo = False
                st.rerun()  # FORÇA ATUALIZAÇÃO IMEDIATA
            st.markdown("---")

    # # ✅ DEBUG VISUAL DIRETO NO CAMPO
    # st.write("---")
    # st.subheader("🔍 Debug - Valores nos Campos")

    # # Mostra o valor que DEVERIA estar no campo
    # st.write(
    #     "Valor que deveria aparecer no campo Filial:",
    #     st.session_state.filial_selecionada["nome"],
    # )
    # st.write(
    #     "Valor que deveria aparecer no campo Grupo:",
    #     st.session_state.grupo_selecionado["nmgrupfili"],
    # )

    # # Mostra session_state completo
    # st.write("Session State completo - Filial:", st.session_state.filial_selecionada)
    # st.write("Session State completo - Grupo:", st.session_state.grupo_selecionado)
