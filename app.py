import streamlit as st
from fpdf import FPDF
from src.main import get_response
from datetime import datetime

# --- Streamlit Page Config ---
st.set_page_config(page_title="Career ChatBot", page_icon="🤖")
st.title("🎓 Career Compass")

# --- Initialize session state ---
if "history" not in st.session_state:
    st.session_state.history = []

# --- User Input Section ---
user_query = st.text_input("Ask your question:")
# Maintain topic context in Streamlit
if "last_topic" not in st.session_state:
    st.session_state.last_topic = None

if user_query:
    # update last topic if a new one is mentioned
    keywords = ["forensic","software engineering", "ai", "machine learning", "cybersecurity", "marketing","upsc"]
    for k in keywords:
        if k.lower() in user_query.lower():
            st.session_state.last_topic = k
            break

    # infer topic if user says "this" or "that field"
    if "this" in user_query.lower() or "that" in user_query.lower():
        if st.session_state.last_topic:
            user_query += f" ({st.session_state.last_topic})"

if st.button("Submit"):
    if user_query:
        with st.spinner("Thinking..."):
            response = get_response(user_query)
        st.session_state.history.append((user_query, response))
        st.text_area("ChatBot Response:", value=response, height=150)

# --- Conversation History ---
st.markdown("### 💬 Conversation History")
for i, (q, a) in enumerate(st.session_state.history, 1):
    st.markdown(f"**Q{i}:** {q}")
    st.markdown(f"**A{i}:** {a}")

# --- Clear and Download Buttons ---
def clear_conversation():
    st.session_state.history = []
    st.success("Conversation cleared!")

def download_conversation():
    class PDF(FPDF):
        def header(self):
            self.set_font("Arial", "B", 14)
            self.cell(0, 10, "Career Compass Guidelines ", ln=True, align="C")
            self.ln(5)

        def footer(self):
            self.set_y(-15)
            self.set_font("Arial", "I", 8)
            self.cell(0, 10, f"Page {self.page_no()}", align="C")

    pdf = PDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    pdf.set_font("Arial", size=12)

    # Timestamp
    timestamp = datetime.now().strftime("%d %b %Y, %I:%M %p")
    pdf.set_font("Arial", "I", 10)
    pdf.cell(0, 10, f"Generated on: {timestamp}", ln=True, align="R")
    pdf.ln(5)

    # Reset to normal font
    pdf.set_font("Arial", size=12)
    page_width = pdf.w - 2 * pdf.l_margin  # Calculate usable width

    # Write conversation
    for i, (q, a) in enumerate(st.session_state.history, 1):
        q = q.replace('\n', ' ')
        a = a.replace('\n', ' ')
        safe_q = q.encode('latin-1', 'replace').decode('latin-1')
        safe_a = a.encode('latin-1', 'replace').decode('latin-1')

        pdf.multi_cell(page_width, 8, f"Q{i}: {safe_q}", align='L')
        pdf.ln(2)
        pdf.multi_cell(page_width, 8, f"A{i}: {safe_a}", align='L')
        pdf.ln(8)

    pdf_file = "conversation.pdf"
    pdf.output(pdf_file)

    with open(pdf_file, "rb") as file:
        st.download_button("📄 Download Conversation as PDF", data=file, file_name=pdf_file, mime="application/pdf")

# --- Button Layout ---
col1, col2 = st.columns(2)
with col1:
    if st.button("🧹 Clear Conversation"):
        clear_conversation()
with col2:
    download_conversation()
