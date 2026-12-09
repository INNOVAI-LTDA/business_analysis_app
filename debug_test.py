"""
Script de diagnóstico para debugging do upload
Execute: streamlit run debug_test.py
"""
import streamlit as st
import pandas as pd
import json
from datetime import datetime

st.set_page_config(page_title="Debug Upload", layout="wide")

st.title("🔍 Diagnóstico de Upload")

# Inicializa contadores de execução
if "execution_count" not in st.session_state:
    st.session_state.execution_count = 0
st.session_state.execution_count += 1

st.info(f"**Execução #{st.session_state.execution_count}**")

# Teste 1: File Uploader com flag
st.subheader("Teste 1: Upload Controlado")

if "upload_processed" not in st.session_state:
    st.session_state.upload_processed = False

uploaded_file = st.file_uploader(
    "Carregar JSON",
    type=["json"],
    key="test_uploader"
)

if uploaded_file is not None and not st.session_state.upload_processed:
    st.warning("⚠️ Arquivo detectado, processando...")
    
    try:
        data = json.load(uploaded_file)
        st.success(f"✅ JSON carregado: {len(data)} chaves encontradas")
        
        # Mostra preview
        with st.expander("Preview dos dados"):
            st.json(data)
        
        st.session_state.upload_processed = True
        
        if st.button("🔄 Aplicar e Recarregar"):
            if "test_uploader" in st.session_state:
                del st.session_state["test_uploader"]
            st.rerun()
            
    except Exception as e:
        st.error(f"❌ Erro: {e}")
        st.session_state.upload_processed = True

if uploaded_file is None:
    st.session_state.upload_processed = False

st.markdown("---")

# Teste 2: Data Editor com limpeza de keys
st.subheader("Teste 2: Data Editor Dinâmico")

if "test_data" not in st.session_state:
    st.session_state.test_data = pd.DataFrame([
        {"ID": "TEST-01", "Valor": "Original"},
        {"ID": "TEST-02", "Valor": "Original"},
    ])

st.write("Dados atuais:")
st.write(st.session_state.test_data)

edited = st.data_editor(
    st.session_state.test_data,
    num_rows="dynamic",
    key="test_editor"
)

if not edited.equals(st.session_state.test_data):
    st.session_state.test_data = edited
    st.success("✅ Dados atualizados")

# Botão para simular upload
if st.button("📥 Simular Upload (Reset Data)"):
    st.session_state.test_data = pd.DataFrame([
        {"ID": "TEST-01", "Valor": "NOVO DADO UPLOAD"},
        {"ID": "TEST-02", "Valor": "NOVO DADO UPLOAD"},
        {"ID": "TEST-03", "Valor": "NOVO DADO UPLOAD"},
    ])
    
    # Limpa key do editor
    if "test_editor" in st.session_state:
        del st.session_state["test_editor"]
    
    st.success("✅ Dados resetados, editor será recriado")
    st.rerun()

st.markdown("---")

# Logs
st.subheader("📊 Logs de Execução")
st.write(f"- Execuções totais: {st.session_state.execution_count}")
st.write(f"- Upload processado: {st.session_state.upload_processed}")
st.write(f"- Keys no session_state: {list(st.session_state.keys())}")