import streamlit as st
import ollama

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Medical SLM Assistant",
    page_icon="🏥",
    layout="centered"
)

st.title("🏥 Medical Symptom Checker AI (SLM)")
st.caption("⚠️ Educational purpose only — not a medical diagnosis system")

# -----------------------------
# SIDEBAR GUIDE (3)
# -----------------------------
st.sidebar.title("💡 How to use")

st.sidebar.markdown("""
✔ Enter your symptoms clearly  
✔ Mention duration if possible  
✔ Example: fever for 2 days  

❌ Do NOT expect exact diagnosis  
❌ This is not a real doctor
""")

# -----------------------------
# WHAT CAN YOU ASK SECTION (2)
# -----------------------------
st.subheader("💡 What you can ask this AI")

st.markdown("""
You can type symptoms like:

- I have fever and headache  
- I am feeling chest pain and dizziness  
- I have cough and sore throat  
- I have stomach pain after eating  
- I feel body pain and fatigue  
- I am vomiting since morning  

👉 Just describe your symptoms in simple words
""")

# -----------------------------
# SYSTEM PROMPT
# -----------------------------
SYSTEM_PROMPT = """
You are a medical symptom checker.

Respond ONLY in the following format:

Condition: One short line.

Possible Cause: One short sentence.

Advice: Maximum 2 short sentences.

Urgency: LOW / MEDIUM / HIGH

Rules:
- Keep the entire response under 50 words.
- Do NOT explain diseases in detail.
- Do NOT use bullet points.
- Do NOT repeat information.
- Do NOT prescribe medicines.
- If symptoms seem severe, simply say "Consult a doctor immediately."
"""
# -----------------------------
# OLLAMA FUNCTION
# -----------------------------
def get_response(user_input):
    response = ollama.chat(
        model="medical-slm",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input}
        ]
    )
    return response["message"]["content"]

# -----------------------------
# INPUT BOX (1 - improved with placeholder)
# -----------------------------
user_input = st.text_area(
    "Enter your symptoms here 👇",
    placeholder="Example: I have fever, headache and body pain for 2 days",
    height=150
)

# -----------------------------
# BUTTONS
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    analyze = st.button("🔍 Analyze Symptoms")

with col2:
    clear = st.button("🧹 Clear")

# -----------------------------
# CLEAR
# -----------------------------
if clear:
    st.rerun()

# -----------------------------
# ANALYZE
# -----------------------------
if analyze:
    if user_input.strip() == "":
        st.warning("Please enter symptoms first.")
    else:
        with st.spinner("Analyzing using Medical SLM..."):
            result = get_response(user_input)

        st.success("Analysis Complete ✅")

        st.markdown("### 🧠 AI Response")
        st.markdown(f"```\n{result}\n```")

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")