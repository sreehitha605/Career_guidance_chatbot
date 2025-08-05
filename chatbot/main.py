import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain.memory import ConversationBufferMemory
from chatbot_response import get_chatbot_response
from resume_analyzer import extract_text_from_pdf, extract_text_from_docx, analyze_resume
from roadmap import generate_roadmap
from interview_tips import get_interview_tips
from fpdf import FPDF
import io
from skill_gap import extract_text_from_docx, extract_text_from_pdf, get_courses, analyze_technical_skill_gap

# Load environment variables
load_dotenv()

# Initialize ChatGroq model
model = ChatGroq(model="llama-3.3-70b-versatile")

# Initialize memory for conversation history
memory = ConversationBufferMemory()

# Sidebar navigation
st.sidebar.title("Career Guidance Chatbot")
option = st.sidebar.radio("Select an option:", ["Q_A Chatbot", "Resume Analysis", "Roadmap Generator", "Interview Tips", "Skill Gap Analysis"])

def convert_text_to_pdf(text, job_role):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

    # Split the text into lines and add each line to the PDF
        for line in text.split('\n'):
            pdf.multi_cell(0, 10, line)

    # Get PDF content as string and encode it
        pdf_output = pdf.output(dest='S').encode('latin1')
    
    # Wrap it in a BytesIO buffer
        return io.BytesIO(pdf_output)

# 1.Q_A Chatbot
if option == "Q_A Chatbot":
    st.header("Welcome to Career Guidance Chatbot")

    # User input field
    prompt = st.text_input("Enter your question about career guidance:")

    # Maintain chat history
    if "history" not in st.session_state:
        st.session_state.history = []

    # Button to get chatbot response
    if st.button("Submit"):
        if prompt:
            history = "\n".join(st.session_state.history)
            response = get_chatbot_response(prompt, history)
        
            st.subheader("Chatbot:")
            st.write(response)
        
            # Store conversation history
            st.session_state.history.append(f"User: {prompt}")
            st.session_state.history.append(f"Chatbot: {response}")

            pdf_buffer = convert_text_to_pdf(response, "Chatbot_Response")

            st.download_button(
                label="Download",
                data=pdf_buffer,
                file_name="Chatbot_Response.pdf",
                mime="application/pdf"
            )
        else:
            st.warning("Please enter a question before submitting.")

# 2.Resume & Interview Assistance
elif option == "Resume Analysis":
    st.title("Resume Analysis")

    uploaded_file = st.file_uploader("Upload your resume (PDF/DOCX)", type=["pdf", "docx"])

    if uploaded_file:
        file_type = uploaded_file.name.split(".")[-1].lower()
        extracted_text = ""

        if file_type == "pdf":
            extracted_text = extract_text_from_pdf(uploaded_file)
        elif file_type == "docx":
            extracted_text = extract_text_from_docx(uploaded_file)
    
        if extracted_text:
            if st.button("Analyze Resume"):
                feedback, score = analyze_resume(extracted_text)
            
                st.subheader("Resume Analysis & Feedback:")
                st.write(feedback)
            
                st.subheader("Resume Efficiency Score:")
                st.write(score)


# 3.Roadmap Generator
elif option == "Roadmap Generator":
    st.header("Career Roadmap Generator")
    st.write("Enter a role to get a custom roadmap with required skills and study resources.")

    role_input = st.text_input("Enter Role (e.g., Data Scientist, Frontend Developer)")

    if st.button("Generate Roadmap"):
        if role_input:
            with st.spinner("Generating roadmap... Please wait..."):
                roadmap = generate_roadmap(role_input)

            #st.subheader("Generated Roadmap")
            st.write(roadmap)

            # Convert text to PDF and get it as a bytes buffer
            pdf_buffer = convert_text_to_pdf(roadmap, role_input)

            st.download_button(
                label="Download",
                data=pdf_buffer,
                file_name=f"{role_input}_Roadmap_Generator.pdf",
                mime="application/pdf"
            )
        else:
            st.warning("Please enter a role to generate a roadmap.")



# 4.Interview tips
elif option == "Interview Tips":
    st.header("Interview Tips & Preparation")
    job_role = st.text_input("Enter the Job Role (e.g., Frontend Developer, Data Scientist):")
    if st.button("Get Interview Tips"):
        if job_role:
            tips = get_interview_tips(job_role)
        
            st.subheader(f"Interview Preparation for {job_role}")
            st.write(tips)

            # Convert text to PDF and get it as a bytes buffer
            pdf_buffer = convert_text_to_pdf(tips, job_role)

            st.download_button(
                label="Download",
                data=pdf_buffer,
                file_name=f"{job_role}_Interview_Tips.pdf",
                mime="application/pdf"
            )
# Skill Gap Analysis
elif option == "Skill Gap Analysis":
    st.header("Resume Technical Skill Gap Analysis")
    st.write("Upload your resume to identify extracted and missing technical skills along with relevant course recommendations.")

    uploaded_file = st.file_uploader("Upload your resume (PDF/DOCX)", type=["pdf", "docx"], accept_multiple_files=False)

    if uploaded_file:
        file_type = uploaded_file.name.split(".")[-1].lower()
        extracted_text = ""

        with st.spinner("Extracting text from resume..."):
            if file_type == "pdf":
                extracted_text = extract_text_from_pdf(uploaded_file)
            elif file_type == "docx":
                extracted_text = extract_text_from_docx(uploaded_file)
    
        if extracted_text:
            st.success("Resume extracted successfully!")
            role = st.text_input("Enter your target job role (e.g., Data Scientist, Backend Developer):")
        
            if st.button("Analyze Resume"):
                if role:
                    gap_analysis = analyze_technical_skill_gap(role, extracted_text)
                
                    st.subheader("Extracted Technical Skills from Resume:")
                    if gap_analysis["extracted_skills"]:
                        st.write(", ".join(gap_analysis["extracted_skills"]))
                    else:
                        st.warning("No technical skills detected in the resume.")
                
                    st.subheader("Missing Technical Skills:")
                    if gap_analysis["missing_skills"]:
                        st.write(", ".join(gap_analysis["missing_skills"]))
                    else:
                        st.success("You already have all the required technical skills for this role!")
                
                    if gap_analysis["recommended_courses"]:
                        st.subheader("Recommended Courses:")
                        for skill, course_links in gap_analysis["recommended_courses"].items():
                            st.write(f"**{skill}:**")
                            st.markdown(f"[Coursera]({course_links['Coursera']}) | [Udemy]({course_links['Udemy']})")
                else:
                    st.warning("Please enter your target job role.")
        else:
            st.error("Failed to extract text from resume. Please try another file.")
    
