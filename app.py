import streamlit as st

if "projetos" not in st.session_state:
    st.session_state.projetos = []

def criar_projeto(nome: str):
    st.session_state.projetos.append({"nome": nome, "tarefas": []})

def adicionar_tarefa(projeto_index: int, descricao: str):
    st.session_state.projetos[projeto_index]["tarefas"].append({"descricao": descricao, "status": "Pendente"})

def concluir_tarefa(projeto_index: int, tarefa_index: int):
    st.session_state.projetos[projeto_index]["tarefas"][tarefa_index]["status"] = "Concluída"

def calcular_progresso(projeto: dict) -> float:
    if len(projeto["tarefas"]) == 0:
        return 0
    concluidas = sum(1 for t in projeto["tarefas"] if t["status"] == "Concluída")
    return concluidas / len(projeto["tarefas"]) * 100


st.title("Gerenciador de Projetos")

menu = st.sidebar.radio("Menu", ["Criar Projeto", "Adicionar Tarefa", "Visualizar Projetos"])

if menu == "Criar Projeto":
    nome = st.text_input("Nome do projeto")
    if st.button("Criar"):
        if nome.strip():
            criar_projeto(nome.strip())
            st.success(f"Projeto '{nome}' criado com sucesso!")

elif menu == "Adicionar Tarefa":
    if not st.session_state.projetos:
        st.warning("Nenhum projeto criado ainda.")
    else:
        projeto_index = st.selectbox("Selecione o projeto", range(len(st.session_state.projetos)), 
                                     format_func=lambda i: st.session_state.projetos[i]["nome"])
        descricao = st.text_input("Descrição da tarefa")
        if st.button("Adicionar"):
            if descricao.strip():
                adicionar_tarefa(projeto_index, descricao.strip())
                st.success("Tarefa adicionada!")

elif menu == "Visualizar Projetos":
    if not st.session_state.projetos:
        st.info("Nenhum projeto criado ainda.")
    else:
        for i, projeto in enumerate(st.session_state.projetos):
            st.subheader(f"{projeto['nome']}")
            progresso = calcular_progresso(projeto)
            st.progress(progresso / 100)
            st.write(f"Progresso: {progresso:.1f}%")

            for j, tarefa in enumerate(projeto["tarefas"]):
                col1, col2 = st.columns([3,1])
                with col1:
                    st.write(f"- {tarefa['descricao']} ({tarefa['status']})")
                with col2:
                    if tarefa["status"] == "Pendente":
                        if st.button("✅ Concluir", key=f"{i}-{j}", on_click=concluir_tarefa, args=(i,j)):
                            pass 

