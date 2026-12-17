import streamlit as st
from pdf_reader import extract_text
from matcher import match_resume

st.set_page_config(page_title="Career Copilot", page_icon="🧭")
st.title("🧭 Career Copilot")
st.write("Upload your resume and paste a job description to see how well you match.")

resume_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
job_text = st.text_area("Paste the job description", height=200)

if st.button("Analyze"):
    if resume_file is None or len(job_text.strip()) < 20:
        st.warning("Please upload a PDF and paste a job description (at least 20 characters).")
    else:
        resume_text = extract_text(resume_file)
        result = match_resume(resume_text, job_text)

        st.metric("Overall match", f"{result['overall']}%")
        st.progress(result["overall"] / 100)
        if result["few_skills"]:
            st.info("Few known skills were found in this job description, so the overall score relies mostly on meaning match.")

        c1, c2, c3 = st.columns(3)
        c1.metric("Skill match", f"{result['score']}%")
        c2.metric("Text similarity", f"{result['text_similarity']}%")
        c3.metric("Meaning match", f"{result['semantic_score']}%")

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("✅ Matched skills")
            st.success(", ".join(result["matched"]) or "None found")
        with col2:
            st.subheader("❌ Missing skills")
            st.error(", ".join(result["missing"]) or "Nothing missing 🎉")

        with st.expander("See how each requirement matched"):
            for d in result["semantic_details"]:
                st.write(f"**{d['requirement']}**")
                st.caption(f"{d['label']} match ({d['similarity']}): {d['best_resume_line']}")