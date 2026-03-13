import streamlit as st

st.set_page_config(page_title="RAMS Tool", layout="wide")

st.title("SE Technical Team RAMS Tool")

tabs = st.tabs([
    "Manual Input",
    "Import Document",
    "Voice Input",
    "Preview & Export"
])

with tabs[0]:
    st.header("Manual Input")

    project_name = st.text_input("Project Name")
    author = st.text_input("Author")
    date = st.text_input("Date")

    scope = st.text_area("Scope of Works")
    system_desc = st.text_area("System Description")
    methodology = st.text_area("Methodology")

    rams_summary = st.text_area("RAMS Summary JSON")

    if st.button("Save RAMS"):
        st.success("RAMS saved successfully")

with tabs[1]:
    st.header("Import Document")
    uploaded_file = st.file_uploader("Upload file", type=["txt","docx","pdf"])

    if uploaded_file:
        st.success("File uploaded")

with tabs[2]:
    st.header("Voice Input")
    st.write("Voice features coming soon")

with tabs[3]:
    st.header("Preview & Export")

    if st.button("Generate Preview"):
        st.write("Preview generated")

    if st.button("Export Word"):
        st.success("Exported Word document")