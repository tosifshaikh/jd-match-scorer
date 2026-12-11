import streamlit as st

from utils import extract_pdf_text,analyze_match,parse_result

st.set_page_config(page_title="JD Match Scorer" , page_icon="🎯")
st.title("🎯 Job Description Match Scorer")
st.write("Upload your resume and paste a job description to see your match score.")

with st.form("match_form"):
    uploaded_file = st.file_uploader("Upload your Resume (PDF)", type="pdf")
    job_description = st.text_area("Paste the job description here")
    submitted = st.form_submit_button("Analyze Match")

if submitted:
    # st.write(f"DEBUG — file: {uploaded_file is not None}, text length: {len(job_description or '')}")
    if uploaded_file is not None and job_description and job_description.strip():
        with st.spinner("Analyzing..."):
            resume_text = extract_pdf_text(uploaded_file)
            if not resume_text:
                st.error("Could not extract text from this PDF. It may be a scanned image.")
            else:
                result = analyze_match(resume_text,job_description)
                if result.startswith("ERROR"):
                    st.error(result)
                else:
                    score,keywords = parse_result(result)
                    if score is None:
                        st.warning("Could not parse a score. Raw output below:")
                        st.text(result)
                    else:
                        st.subheader("Match Score")
                        st.progress(score / 100)
                        st.metric(label="Score", value=f"{score}/100")
                        st.subheader("Missing Keywords")
                        if keywords:
                            cols = st.columns(3)
                            for i,kw in enumerate(keywords):
                                cols[i%3].markdown(f"`{kw}`")
                        else:
                            st.success("No missing keywords identified.")

                        with st.expander("Raw model output"):
                            st.text(result)
                    """st.subheader("Result")
                    st.text(result) """
    else:
        st.warning("Please provide both a resume and a job description")