import streamlit as st

st.markdown(
    """
    <style>
    
    .main {
        background-color: #1a1a1a;
        color: #d4af37;
    }
    .stApp {
        background-color: #0d0d0d;
    }
    
    .stButton button {
        background-color: #333333;
        color: #d4af37;
        border: 2px solid #d4af37;
        border-radius: 8px;
        font-size: 18px;
        font-family: 'Georgia', serif;
        padding: 8px 20px;
    }
    .stButton button:hover {
        background-color: #d4af37;
        color: #0d0d0d;
    }
    
    .stProgress > div > div > div > div {
        background-color: #d4af37;
    }
    h1, h2, h3, h4 {
        font-family: 'Georgia', serif;
        color: #d4af37;
        text-shadow: 2px 2px 5px black;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Sistema de projetos

if "projetos" not in st.session_state:
    st.session_state.projetos = []

def criar_projeto(nome):
    st.session_state.projetos.append({"nome": nome, "tarefas": []})

def adicionar_tarefa(nome_projeto, descricao):
    for projeto in st.session_state.projetos:
        if projeto["nome"] == nome_projeto:
            projeto["tarefas"].append({"descricao": descricao, "status": "Pendente"})

def concluir_tarefa(nome_projeto, indice_tarefa):
    for projeto in st.session_state.projetos:
        if projeto["nome"] == nome_projeto:
            projeto["tarefas"][indice_tarefa]["status"] = "Concluída"

def calcular_progresso(projeto):
    if len(projeto["tarefas"]) == 0:
        return 0
    concluidas = sum(1 for t in projeto["tarefas"] if t["status"] == "Concluída")
    return int((concluidas / len(projeto["tarefas"])) * 100)


# Interface

st.title("Ornstein & Smough")
st.markdown("Entre na arena dos projetos. Sofra. Sofra. Sofra. Sofra. Vença.")

menu = st.sidebar.selectbox("Menu", ["Criar Projeto", "Adicionar Tarefa", "Visualizar Projeto"])

if menu == "Criar Projeto":
    nome = st.text_input("Nome do Projeto")
    if st.button("Criar Projeto"):
        if nome:
            criar_projeto(nome)
            st.success(f"Projeto **{nome}** criado com sucesso!")

elif menu == "Adicionar Tarefa":
    if not st.session_state.projetos:
        st.warning("Nenhum projeto criado ainda!")
    else:
        projeto_escolhido = st.selectbox("Selecione o Projeto", [p["nome"] for p in st.session_state.projetos])
        descricao = st.text_input("Descrição da Tarefa")
        if st.button("Adicionar Tarefa"):
            adicionar_tarefa(projeto_escolhido, descricao)
            st.success(f"Tarefa adicionada ao projeto **{projeto_escolhido}**!")

elif menu == "Visualizar Projeto":
    if not st.session_state.projetos:
        st.warning("Nenhum projeto criado ainda!")
    else:
        projeto_escolhido = st.selectbox("Selecione o Projeto", [p["nome"] for p in st.session_state.projetos])
        for projeto in st.session_state.projetos:
            if projeto["nome"] == projeto_escolhido:
                st.subheader(f"Projeto: {projeto['nome']}")
                progresso = calcular_progresso(projeto)
                st.progress(progresso)
                st.write(f"Progresso: {progresso}%")

                for i, tarefa in enumerate(projeto["tarefas"]):
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.write(f"- {tarefa['descricao']} ({tarefa['status']})")
                    with col2:
                        if tarefa["status"] == "Pendente":
                            if st.button("✅ Concluir", key=f"{projeto_escolhido}_{i}", on_click=concluir_tarefa, args=(projeto_escolhido, i)):
                                pass

st.audio("song/Ornstein & Smough - Motoi Sakuraba (youtube) (1).mp3", format="audio/mp3")
# Trilha brabíssima
# Que que é pá fala?