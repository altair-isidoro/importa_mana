import streamlit as st
from pages.telas import tela_principal
from utils.utils import login

# Configuração da página
st.set_page_config(page_title="Sistema de Importação", layout="wide")
# REMOVE A SIDEBAR - Adicione este CSS
st.markdown(
    """
    <style>
        /* Esconde a sidebar completamente */
        section[data-testid="stSidebar"] {
            display: none !important;
        }
        
        /* Expande o conteúdo principal para ocupar o espaço todo */
        section.main .block-container {
            padding-top: 1rem;
            max-width: 100%;
        }
        
        /* Remove o padding lateral se quiser mais espaço */
        .css-1d391kg {
            padding-top: 0rem;
        }
    </style>
""",
    unsafe_allow_html=True,
)

if __name__ == "__main__":
    if "logado" not in st.session_state:
        st.session_state.logado = False
        st.session_state.usuario = ""

    if not st.session_state.logado:
        login()
    else:
        if not st.session_state.usuario:
            st.error("Erro de sessão - faça login novamente")
            st.session_state.logado = False
            st.rerun()
        else:
            tela_principal()
