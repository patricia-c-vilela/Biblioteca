import streamlit as st
from controller.livro_controller import cadastrar_livro, obter_livros
from dados.database import criar_tabela

#Cria tabela na inicialização
criar_tabela()

st.title('Cadastro de Livros')

#Formulário
st.subheader('Adicionar novo livro')
with st.form('form_livro'):
    isbn = st.text_input ('ISBN')
    titulo = st.text_input('Título')
    submitted = st.form_submit_button('Cadastrar')

    if submitted:
        mensagem = cadastrar_livro(isbn, titulo)
        st.success(mensagem)
#Listagem
st.subheader('Livros cadastrados')
livros = obter_livros()

if livros:
    for l in livros:
        st.write(f'**ISBN:** {l[0]} | **Título:** {l[1]}')
else:
    st.info('Nenhum livro cadastrado ainda.')

st.title("Gerenciamento de Usuários")

# Formulário do usuário
st.subheader("Cadastrar novo usuário")

from controller.usuario_controller import cadastrar_usuario, obter_usuarios

with st.form("form_usuario"):
    cpf = st.text_input("CPF")
    nome = st.text_input("Nome")
    submitted_user = st.form_submit_button("Cadastrar Usuário")

    if submitted_user:
        mensagem = cadastrar_usuario(cpf, nome)
        st.success(mensagem)

# Listagem de usuários
st.subheader("Usuários cadastrados")
usuarios = obter_usuarios()

if usuarios:
    for u in usuarios:
        st.write(f"**CPF:** {u[0]} | **Nome:** {u[1]}")
else:
    st.info("Nenhum usuário cadastrado ainda.")