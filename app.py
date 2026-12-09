import streamlit as st
import pandas as pd
import json
from datetime import datetime

# ============================================================
# CONFIGURAÇÃO DA PÁGINA
# ============================================================
st.set_page_config(
    page_title="Plataforma IA - Análise de Negócios (BABOK)",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# DADOS INICIAIS (BASE DO SEU DOCUMENTO)
# ============================================================
@st.cache_data
def load_initial_data():
    return {
        "metadata": {
            "titulo": "Plataforma Gerenciada de IA (PaaS)",
            "data_criacao": "09/12/2026",
            "base_referencial": "BABOK v3",
            "status": "Em Refinamento",
            "autor": ""
        },
        "bacccm": pd.DataFrame([
            {"Conceito": "Change (Mudança)", "Descrição": "Transição de modelo tradicional para Plataforma Gerenciada de IA (PaaS) baseada em arquitetura desacoplada.", "Status": "✅ Definido"},
            {"Conceito": "Need (Necessidade)", "Descrição": "Mitigação de Vendor Lock-in, obsolescência de LLMs, volatilidade de custos e compliance (LGPD).", "Status": "✅ Definido"},
            {"Conceito": "Solution (Solução)", "Descrição": "Arquitetura em 4 camadas (Orquestração, AI Gateway, Dados Desacoplados, Observabilidade) + Managed Services.", "Status": "✅ Definido"},
            {"Conceito": "Context (Contexto)", "Descrição": "Mercado de IA em maturação (2026), valor na orquestração, governança e aplicação específica.", "Status": "✅ Definido"},
            {"Conceito": "Value (Valor)", "Descrição": "Future-proofing, previsibilidade financeira (FinOps), redução de time-to-market e conformidade.", "Status": "✅ Definido"},
            {"Conceito": "Stakeholder 1", "Descrição": "Internos: Engenharia, SDRs/Executivos de Vendas, Financeiro.", "Status": "✅ Definido"},
            {"Conceito": "Stakeholder 2", "Descrição": "Externos: Clientes (CTOs/CIOs, CFOs, CEOs), Provedores de LLM, ANPD.", "Status": "✅ Definido"},
        ]),
        "br": pd.DataFrame([
            {"ID": "BR-01", "Requisito": "Estabelecer MRR baseado em plataforma (PaaS).", "Prioridade": "Alta"},
            {"ID": "BR-02", "Requisito": "Reduzir Churn por obsolescência ou picos de custos.", "Prioridade": "Alta"},
            {"ID": "BR-03", "Requisito": "Atingir margens superiores via FinOps centralizado.", "Prioridade": "Média"},
        ]),
        "sr": pd.DataFrame([
            {"ID": "SR-01", "Stakeholder": "CTO/CIO", "Requisito": "Troca de provedores sem refatoração (Zero Vendor Lock-in).", "Prioridade": "Alta"},
            {"ID": "SR-02", "Stakeholder": "CFO", "Requisito": "Fatura previsível com budget caps por departamento.", "Prioridade": "Alta"},
            {"ID": "SR-03", "Stakeholder": "DPO/Jurídico", "Requisito": "Mascaramento de PII antes de LLMs externas (LGPD).", "Prioridade": "Crítica"},
            {"ID": "SR-04", "Stakeholder": "DevOps", "Requisito": "Infraestrutura 100% replicável via IaC.", "Prioridade": "Média"},
        ]),
        "fr": pd.DataFrame([
            {"ID": "FR-01", "Funcionalidade": "AI Gateway", "Descrição": "Roteamento via API unificada."},
            {"ID": "FR-02", "Funcionalidade": "Fallback Automático", "Descrição": "Redirecionamento em caso de erro 5xx/timeout."},
            {"ID": "FR-03", "Funcionalidade": "Governança PII", "Descrição": "Ofuscação (Regex/NER) no payload."},
            {"ID": "FR-04", "Funcionalidade": "Re-indexação RAG", "Descrição": "Re-indexação em background de embeddings."},
        ]),
        "nfr": pd.DataFrame([
            {"ID": "NFR-01", "Categoria": "Portabilidade", "Requisito": "100% via código (Terraform/Ansible).", "Métrica": "100% dos recursos"},
            {"ID": "NFR-02", "Categoria": "Desempenho", "Requisito": "Overhead de latência do Gateway.", "Métrica": "< 50ms/req"},
            {"ID": "NFR-03", "Categoria": "Confiabilidade", "Requisito": "Self-healing e disponibilidade.", "Métrica": "99.9% SLA"},
            {"ID": "NFR-04", "Categoria": "Observabilidade", "Requisito": "Métricas via OpenTelemetry.", "Métrica": "Tempo real"},
        ]),
        "tr": pd.DataFrame([
            {"ID": "TR-01", "Requisito": "Wrapper para Legados", "Descrição": "Adaptador leve para sistemas brownfield."},
            {"ID": "TR-02", "Requisito": "Playbook de Onboarding", "Descrição": "Guia de migração para equipe interna."},
        ]),
        "knowledge_areas": pd.DataFrame([
            {"Área": "BA Planning and Monitoring", "Atividade": "Definir colaboração BA + arquitetos para regras de fallback/rate-limiting."},
            {"Área": "Elicitation and Collaboration", "Atividade": "Workshops com CTOs/CFOs para validar dor do Vendor Lock-in."},
            {"Área": "Requirements Life Cycle Mgmt", "Atividade": "Controlar mudanças em SLAs com novos modelos de LLM."},
            {"Área": "Strategy Analysis", "Atividade": "Análise de Risco + Estratégia de Mudança (horas → PaaS)."},
            {"Área": "RADD", "Atividade": "Interface Analysis (API Gateway) + NFR Analysis (SLAs)."},
            {"Área": "Solution Evaluation", "Atividade": "Mensurar valor pós-implantação (redução de custo/req)."},
        ]),
        "techniques": pd.DataFrame([
            {"Técnica": "Business Model Canvas", "Aplicação": "Mapear proposta de valor vs custos/receitas."},
            {"Técnica": "Risk Analysis and Management", "Aplicação": "Quantificar impacto financeiro do Vendor Lock-in."},
            {"Técnica": "Decision Analysis", "Aplicação": "Selecionar AI Gateway (LiteLLM vs Portkey vs Kong)."},
            {"Técnica": "Scope Modelling", "Aplicação": "Definir limites In-Scope vs Out-of-Scope."},
        ]),
        "decision_alternatives": pd.DataFrame([
            {"ID": "A", "Nome": "LiteLLM (OSS/Self-Hosted)", "Descrição": "Proxy open-source para +100 provedores.", "Prós": "Custo zero, customizável, fallback nativo.", "Contras": "Requer hospedagem/manutenção interna."},
            {"ID": "B", "Nome": "Portkey (SaaS/Self-Hosted)", "Descrição": "Plataforma de observabilidade e roteamento.", "Prós": "UI excelente para FinOps, fallback visual.", "Contras": "SaaS pode violar LGPD; self-hosted é caro."},
            {"ID": "C", "Nome": "Kong AI Gateway", "Descrição": "Extensão do Kong com plugins de IA.", "Prós": "Enterprise, plugins de transformação PII.", "Contras": "Curva íngreme, overhead maior."},
            {"ID": "D", "Nome": "Custom Proxy (Go/Node)", "Descrição": "Proxy próprio do zero.", "Prós": "Controle absoluto, zero vendor.", "Contras": "Alto custo de desenvolvimento/manutenção."},
        ]),
        "decision_criteria": pd.DataFrame([
            {"ID": "C1", "Critério": "Segurança/PII (LGPD)", "Peso": 5, "Justificativa": "Critério eliminatório - vazamento inaceitável."},
            {"ID": "C2", "Critério": "Roteamento/Fallback", "Peso": 4, "Justificativa": "Essencial para 'infraestrutura blindada'."},
            {"ID": "C3", "Critério": "Observabilidade/FinOps", "Peso": 4, "Justificativa": "Necessário para recorrência e otimização."},
            {"ID": "C4", "Critério": "TCO", "Peso": 3, "Justificativa": "Licenças + infra + horas de engenharia."},
            {"ID": "C5", "Critério": "Desempenho (Latência)", "Peso": 3, "Justificativa": "Não pode degradar UX."},
            {"ID": "C6", "Critério": "Time-to-Market", "Peso": 2, "Justificativa": "Importante mas secundário."},
        ]),
        "scope_context": pd.DataFrame([
            {"Entidade": "Apps dos Clientes", "Entrada": "Requisições de IA (prompts, contexto).", "Saída": "Respostas LLM, erros, metadados (tokens, latência)."},
            {"Entidade": "Provedores LLM Externos", "Entrada": "Respostas brutas, webhooks.", "Saída": "Prompts processados (após PII), chaves roteadas."},
            {"Entidade": "Equipe Ops/DevOps", "Entrada": "Configurações, regras fallback, rate-limits.", "Saída": "Alertas (Prometheus/Grafana), relatórios FinOps."},
            {"Entidade": "Banco Vetorial do Cliente", "Entrada": "Consultas RAG.", "Saída": "Contexto recuperado (chunks) para prompt."},
        ]),
        "scope_matrix": pd.DataFrame([
            {"Componente": "Lógica de Negócio do App", "In-Scope": "Apenas rotear requisição/resposta.", "Out-of-Scope": "UI, regras de negócio, apresentação."},
            {"Componente": "Mascaramento PII", "In-Scope": "Ofuscação (***-***-123-45) no payload.", "Out-of-Scope": "DLP completo de arquivos anexos."},
            {"Componente": "Banco Vetorial (RAG)", "In-Scope": "Conector padrão para buscar contexto.", "Out-of-Scope": "Hospedagem, ETL, re-indexação."},
            {"Componente": "Disponibilidade LLM", "In-Scope": "Detectar falha e acionar fallback < 500ms.", "Out-of-Scope": "Garantir SLA do provedor."},
            {"Componente": "Faturamento", "In-Scope": "Relatório de consumo por tenant.", "Out-of-Scope": "Integração com ERP/Billing do cliente."},
            {"Componente": "Infra do Cliente", "In-Scope": "Nenhuma (plataforma managed).", "Out-of-Scope": "Provisionar servidores/redes/IAM."},
        ]),
        "user_classes": pd.DataFrame([
            {"Classe": "Administrador da Plataforma", "Descrição": "Configura provedores, fallback, monitora saúde global e custos."},
            {"Classe": "Tenant Admin (Cliente)", "Descrição": "Visualiza dashboards de consumo, configura rate-limits, logs."},
            {"Classe": "Sistema Cliente (Service Account)", "Descrição": "App backend que faz chamadas programáticas à API."},
            {"Classe": "Auditor de Compliance", "Descrição": "Relatórios de conformidade (leitura apenas)."},
        ]),
        "scope_risks": pd.DataFrame([
            {"ID": "R1", "Risco": "Scope Creep via Solicitações", "Descrição": "Cliente pede limpeza de banco vetorial.", "Mitigação": "Matriz de Escopo como contrato; Out-of-Scope vira Change Request."},
            {"ID": "R2", "Risco": "Integrações Legadas", "Descrição": "Cliente exige protocolo obsoleto.", "Mitigação": "Suporte apenas RESTful + Bearer/API Key; custom = projeto à parte."},
        ]),
    }

# ============================================================
# INICIALIZAÇÃO DO SESSION STATE
# ============================================================
if "data" not in st.session_state:
    st.session_state.data = load_initial_data()

data = st.session_state.data

# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.title("📊 BABOK Analyzer")
    st.markdown("---")
    
    # Metadados editáveis
    st.subheader("📋 Metadados")
    data["metadata"]["titulo"] = st.text_input("Título", value=data["metadata"]["titulo"])
    data["metadata"]["autor"] = st.text_input("Autor", value=data["metadata"]["autor"])
    data["metadata"]["status"] = st.selectbox(
        "Status", 
        ["Em Refinamento", "Em Revisão", "Aprovado", "Congelado"],
        index=["Em Refinamento", "Em Revisão", "Aprovado", "Congelado"].index(data["metadata"]["status"])
    )
    
    st.markdown("---")
    
    # Ações
    st.subheader("⚙️ Ações")
    
    # Exportar JSON
    json_str = json.dumps({
        "metadata": data["metadata"],
        **{k: v.to_dict(orient="records") for k, v in data.items() if isinstance(v, pd.DataFrame)}
    }, ensure_ascii=False, indent=2)
    
    st.download_button(
        "📥 Exportar JSON",
        data=json_str,
        file_name=f"babok_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
        mime="application/json",
        use_container_width=True
    )
    
    # Exportar Markdown
    def generate_markdown():
        md = f"# {data['metadata']['titulo']}\n\n"
        md += f"**Data:** {data['metadata']['data_criacao']} | **Base:** {data['metadata']['base_referencial']} | **Status:** {data['metadata']['status']}\n\n"
        md += f"**Autor:** {data['metadata']['autor']}\n\n---\n\n"
        
        md += "## 1. BACCM™\n\n"
        md += data["bacccm"].to_markdown(index=False) + "\n\n"
        
        md += "## 2. Business Requirements (BR)\n\n"
        md += data["br"].to_markdown(index=False) + "\n\n"
        
        md += "## 3. Stakeholder Requirements (SR)\n\n"
        md += data["sr"].to_markdown(index=False) + "\n\n"
        
        md += "## 4. Functional Requirements (FR)\n\n"
        md += data["fr"].to_markdown(index=False) + "\n\n"
        
        md += "## 5. Non-Functional Requirements (NFR)\n\n"
        md += data["nfr"].to_markdown(index=False) + "\n\n"
        
        md += "## 6. Transition Requirements (TR)\n\n"
        md += data["tr"].to_markdown(index=False) + "\n\n"
        
        md += "## 7. Áreas de Conhecimento BABOK\n\n"
        md += data["knowledge_areas"].to_markdown(index=False) + "\n\n"
        
        md += "## 8. Técnicas Recomendadas\n\n"
        md += data["techniques"].to_markdown(index=False) + "\n\n"
        
        md += "## 9. Decision Analysis - Alternativas\n\n"
        md += data["decision_alternatives"].to_markdown(index=False) + "\n\n"
        
        md += "## 10. Decision Analysis - Critérios\n\n"
        md += data["decision_criteria"].to_markdown(index=False) + "\n\n"
        
        md += "## 11. Scope Modelling - Contexto\n\n"
        md += data["scope_context"].to_markdown(index=False) + "\n\n"
        
        md += "## 12. Scope Modelling - Matriz In/Out\n\n"
        md += data["scope_matrix"].to_markdown(index=False) + "\n\n"
        
        md += "## 13. Classes de Usuário\n\n"
        md += data["user_classes"].to_markdown(index=False) + "\n\n"
        
        md += "## 14. Riscos de Escopo\n\n"
        md += data["scope_risks"].to_markdown(index=False) + "\n"
        
        return md
    
    st.download_button(
        "📄 Exportar Markdown",
        data=generate_markdown(),
        file_name=f"babok_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
        mime="text/markdown",
        use_container_width=True
    )
    
    # Reset
    if st.button("🔄 Resetar para Dados Iniciais", use_container_width=True):
        st.session_state.data = load_initial_data()
        st.rerun()
    
    st.markdown("---")
    st.caption(f"Última atualização: {datetime.now().strftime('%d/%m/%Y %H:%M')}")

# ============================================================
# CONTEÚDO PRINCIPAL - ABAS
# ============================================================
st.title(f"📊 {data['metadata']['titulo']}")
st.caption(f"Base Referencial: {data['metadata']['base_referencial']} | Status: {data['metadata']['status']}")

tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "🎯 BACCM",
    "📋 Requisitos",
    "🧠 Áreas BABOK",
    "🛠️ Técnicas",
    "⚖️ Decision Analysis",
    "🔭 Scope Modelling",
    "⚠️ Riscos"
])

# ============================================================
# TAB 1: BACCM
# ============================================================
with tab1:
    st.header("Business Analysis Core Concept Model (BACCM™)")
    st.info("Edite os conceitos fundamentais. Adicione novas linhas diretamente na tabela.")
    edited = st.data_editor(
        data["bacccm"],
        num_rows="dynamic",
        use_container_width=True,
        key="bacccm_editor",
        column_config={
            "Conceito": st.column_config.TextColumn("Conceito", width="small"),
            "Descrição": st.column_config.TextColumn("Descrição", width="large"),
            "Status": st.column_config.SelectboxColumn("Status", options=["✅ Definido", "🔲 A preencher", "⏳ Em revisão"], width="small"),
        }
    )
    data["bacccm"] = edited

# ============================================================
# TAB 2: REQUISITOS
# ============================================================
with tab2:
    st.header("Requirements Classification Schema")
    
    sub1, sub2, sub3, sub4, sub5 = st.tabs(["BR", "SR", "FR", "NFR", "TR"])
    
    with sub1:
        st.subheader("Business Requirements (BR) — O Porquê")
        data["br"] = st.data_editor(
            data["br"], num_rows="dynamic", use_container_width=True, key="br_editor",
            column_config={"Prioridade": st.column_config.SelectboxColumn("Prioridade", options=["Crítica", "Alta", "Média", "Baixa"])}
        )
    
    with sub2:
        st.subheader("Stakeholder Requirements (SR) — As Necessidades")
        data["sr"] = st.data_editor(
            data["sr"], num_rows="dynamic", use_container_width=True, key="sr_editor",
            column_config={"Prioridade": st.column_config.SelectboxColumn("Prioridade", options=["Crítica", "Alta", "Média", "Baixa"])}
        )
    
    with sub3:
        st.subheader("Functional Requirements (FR) — O Quê")
        data["fr"] = st.data_editor(data["fr"], num_rows="dynamic", use_container_width=True, key="fr_editor")
    
    with sub4:
        st.subheader("Non-Functional Requirements (NFR) — O Como")
        data["nfr"] = st.data_editor(data["nfr"], num_rows="dynamic", use_container_width=True, key="nfr_editor")
    
    with sub5:
        st.subheader("Transition Requirements (TR) — A Transição")
        data["tr"] = st.data_editor(data["tr"], num_rows="dynamic", use_container_width=True, key="tr_editor")

# ============================================================
# TAB 3: ÁREAS DE CONHECIMENTO
# ============================================================
with tab3:
    st.header("Áreas de Conhecimento BABOK")
    st.info("Mapeamento das 6 áreas do BABOK com atividades específicas para o projeto.")
    data["knowledge_areas"] = st.data_editor(
        data["knowledge_areas"], num_rows="dynamic", use_container_width=True, key="ka_editor"
    )

# ============================================================
# TAB 4: TÉCNICAS
# ============================================================
with tab4:
    st.header("Técnicas BABOK Recomendadas")
    st.info("Técnicas que serão aplicadas para operacionalizar a análise.")
    data["techniques"] = st.data_editor(
        data["techniques"], num_rows="dynamic", use_container_width=True, key="tech_editor"
    )

# ============================================================
# TAB 5: DECISION ANALYSIS
# ============================================================
with tab5:
    st.header("Decision Analysis — Escolha do AI Gateway")
    
    da1, da2 = st.tabs(["🔀 Alternativas", "📊 Critérios de Seleção"])
    
    with da1:
        st.subheader("Alternativas Identificadas")
        data["decision_alternatives"] = st.data_editor(
            data["decision_alternatives"], num_rows="dynamic", use_container_width=True, key="da_alt_editor",
            column_config={
                "ID": st.column_config.TextColumn("ID", width="small"),
                "Nome": st.column_config.TextColumn("Nome", width="medium"),
                "Descrição": st.column_config.TextColumn("Descrição", width="large"),
                "Prós": st.column_config.TextColumn("Prós", width="large"),
                "Contras": st.column_config.TextColumn("Contras", width="large"),
            }
        )
    
    with da2:
        st.subheader("Critérios de Seleção (Ponderados)")
        data["decision_criteria"] = st.data_editor(
            data["decision_criteria"], num_rows="dynamic", use_container_width=True, key="da_crit_editor",
            column_config={
                "Peso": st.column_config.NumberColumn("Peso (1-5)", min_value=1, max_value=5, step=1),
            }
        )
        
        # Visualização rápida
        st.markdown("---")
        st.subheader("📈 Distribuição de Pesos")
        if not data["decision_criteria"].empty:
            chart_data = data["decision_criteria"][["Critério", "Peso"]].set_index("Critério")
            st.bar_chart(chart_data)

# ============================================================
# TAB 6: SCOPE MODELLING
# ============================================================
with tab6:
    st.header("Scope Modelling — Limites da Plataforma")
    
    sc1, sc2, sc3 = st.tabs(["🌐 Diagrama de Contexto", "📋 Matriz In/Out", "👥 Classes de Usuário"])
    
    with sc1:
        st.subheader("Entidades Externas e Interações")
        data["scope_context"] = st.data_editor(
            data["scope_context"], num_rows="dynamic", use_container_width=True, key="sc_ctx_editor"
        )
    
    with sc2:
        st.subheader("Matriz de Escopo (In-Scope vs Out-of-Scope)")
        st.warning("⚠️ Esta matriz é seu contrato contra scope creep. Use-a em negociações.")
        data["scope_matrix"] = st.data_editor(
            data["scope_matrix"], num_rows="dynamic", use_container_width=True, key="sc_mat_editor"
        )
    
    with sc3:
        st.subheader("Classes de Usuário")
        data["user_classes"] = st.data_editor(
            data["user_classes"], num_rows="dynamic", use_container_width=True, key="sc_uc_editor"
        )

# ============================================================
# TAB 7: RISCOS
# ============================================================
with tab7:
    st.header("Riscos de Escopo e Mitigações")
    st.info("Riscos identificados conforme BABOK (Requirements Life Cycle Management) e SWEBOK (Configuration Management).")
    data["scope_risks"] = st.data_editor(
        data["scope_risks"], num_rows="dynamic", use_container_width=True, key="risk_editor"
    )

# ============================================================
# FOOTER
# ============================================================
st.markdown("---")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("BRs Definidos", len(data["br"]))
with col2:
    st.metric("Requisitos Totais", len(data["br"]) + len(data["sr"]) + len(data["fr"]) + len(data["nfr"]) + len(data["tr"]))
with col3:
    st.metric("Riscos Mapeados", len(data["scope_risks"]))