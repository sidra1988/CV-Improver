import streamlit as st
import google.generativeai as genai

# =========================
# CONFIGURE GEMINI
# =========================
genai.configure(api_key="AIzaSyBVnR-v5x9lKhNbijHLTETC_N-nnfbYlTk")

model = genai.GenerativeModel("gemini-1.5-flash-002")

# =========================
# FUNCTION: IMPROVE CV
# =========================
def improve_cv(cv_text):
    prompt = f"""
You are an expert CV/resume writer and career coach.

Improve this CV:

1. Make it professional
2. Fix grammar and clarity
3. Add strong action verbs
4. Make ATS-friendly
5. Improve structure

Return:
- Improved CV
- Key improvements
- ATS tips

CV:
{cv_text}
"""
    response = model.generate_content(prompt)
    return response.text

# =========================
# STREAMLIT UI
# =========================
st.set_page_config(page_title="CV Improver AI", layout="centered")

st.title("📄 CV / Resume Improver AI")
st.write("Turn your basic CV into a professional ATS-friendly resume using AI")

cv_input = st.text_area("Paste your CV here", height=250)

if st.button("✨ Improve My CV"):
    if cv_input.strip() == "":
        st.warning("Please enter your CV text")
    else:
        with st.spinner("Improving your CV..."):
            result = improve_cv(cv_input)
        st.success("Done!")
        st.markdown(result)
