import sys
from pathlib import Path
import streamlit as st
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT/"src"),str(ROOT)]
from utils.ui_helpers import api_configured
st.set_page_config(page_title="NetSage AI",page_icon="🌿",layout="wide")
st.markdown("""<style>
.stApp{background:#fbfdfb;color:#26332b}
[data-testid="stSidebar"]{background:#f4faf4;border-right:1px solid #dcebdd}
</style>""",unsafe_allow_html=True)
st.title("NetSage AI")
st.caption("AI-Assisted Network Troubleshooting & Security Analysis")
st.info("Evidence-driven diagnosis with deterministic validation, AI reasoning and human oversight.")
with st.sidebar:
 st.header("System Status")
 st.success("Rule Engine  ✓ Ready")
 st.info("AI Provider  ✓ Configured" if api_configured() else "AI Provider  ⚠ API Key Missing")
 st.success("Security Insight  ✓ Ready"); st.success("Human Review  ✓ Ready")
st.subheader("Start with Troubleshooting")
st.write("Select a real network case and run the evidence-driven analysis workflow.")
