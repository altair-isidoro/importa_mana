import streamlit as st
from db.db import verifica_usuario


def login():
    # Remove TODOS os espaços padrão
    st.markdown(
        """
        <style>
            .main .block-container {
                padding-top: 0rem;
                padding-bottom: 0rem;
            }
            /* Centralização direta */
            .centered {
                position: absolute;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
                width: 100%;
                max-width: 400px;
            }
        </style>
    """,
        unsafe_allow_html=True,
    )

    # Container absolutamente centralizado
    st.markdown('<div class="centered">', unsafe_allow_html=True)

    # Caixa do login
    with st.container():
        st.markdown(
            """
            <style>
                div[data-testid="stVerticalBlock"] {
                    border: 2px solid #e0e0e0;
                    border-radius: 10px;
                    padding: 2rem;
                    background-color: #fafafa;
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                }
            </style>
        """,
            unsafe_allow_html=True,
        )

        st.markdown(
            '<h2 style="text-align: center;">🔐 Login</h2>', unsafe_allow_html=True
        )

        with st.form("login_form"):
            usuario = st.text_input("E-mail", placeholder="seu.email@empresa.com")
            senha = st.text_input("Senha", type="password", placeholder="••••••••")

            if st.form_submit_button("Entrar", use_container_width=True):
                if verifica_usuario(usuario, senha):
                    st.session_state.logado = True
                    st.session_state.usuario = usuario
                    st.rerun()
                else:
                    st.error("E-mail ou senha incorretos")

    st.markdown("</div>", unsafe_allow_html=True)
