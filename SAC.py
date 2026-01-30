#Importa biblioteca externa e interna para a funcionalidade do programa
import streamlit as st
import time
import base64

st.set_page_config(page_title = "Menu de Serviço", page_icon = "Imagem.png", layout = "centered")

st.markdown("**<h1 style = 'text-align: center; color: white;'> Menu de Serviço </h1>**", unsafe_allow_html = True)
st.markdown("<h3 style = 'text-align: center; color: white;'> Informe uma Opção </h3>", unsafe_allow_html = True)

st.text("\n")
if 'clicar' not in st.session_state:
        st.session_state['clicar'] = False

#Cria uma função que ao clicar no botão, o menu se abre
def abrir():
     st.session_state['clicar'] = True

#Cria uma função que ao clicar no botão, o menu se fecha
def fechar():
     st.session_state['clicar'] = False

#Cria uma função que realizará a animação de caractere
def animacao(texto):
     for letra in texto.split(" "):
          yield letra + " "
          time.sleep(0.1)

#Cria uma função que reproduzirá um som ao clicar no botão
def audio(arquivo: str):
     try:
          with open(arquivo, "rb") as b:
               ler = b.read()
               bs64 = base64.b64encode(ler).decode()
               dado = f"""<audio autoplay = "True" style = "display: none;"><source src = "data: audio/mp3;base64,{bs64}" type = "audio/mp3"></audio>"""
               st.markdown(dado, unsafe_allow_html = True)
     except FileNotFoundError:
          st.error(f"**Arquivo de áudio '{arquivo}' não encontrado ⚠️**")
          pass

#Ao clicar na opção de entrada, o menu se abre
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    st.button("**1 -** Avaliar o SAC", on_click = abrir, use_container_width = True)
if st.session_state['clicar']:
    st.divider()
    avaliacao = st.slider("De 0 a 100, como você avalia o nosso SAC?:")
    if avaliacao >= 70 and avaliacao <= 100:
         st.text_input("Envie um feedback para nós (Opcional):")
         st.success("Atendimento avaliado como de qualidade 😀")
    elif avaliacao >= 50 and avaliacao <= 69:
         st.text_input("Envie um feedback para nós (Opcional):")
         st.warning("Atendimento avaliado como neutro 😐")
    elif avaliacao >= 0 and avaliacao <= 49:
         st.text_input("Envie um feedback para nós (Opcional):")
         st.info("Atendimento avaliado como insastifatório ☹️")

    enviar = st.button("**Avaliar**")
    if enviar:
         st.success("**Avaliação realizada ✅**")
         st.divider()

#Ao clicar na opção de saída, o menu se fecha
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    if st.button("**2** - Sair do Menu", on_click = fechar, use_container_width = True):
         audio("Audio.mp3")
         mensagem = "**Saindo do menu... 👋**"
         st.write_stream(animacao(mensagem))