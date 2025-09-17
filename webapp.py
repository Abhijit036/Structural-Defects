import streamlit as st
import google.generativeai as genai
from PIL import Image
import os

# Configure the model
key = os.getenv('GOOGLE_API_KEY')
genai.configure(api_key=key)
model = genai.GenerativeModel("gemini-2.5-flash-lite")

# Upload and show image
st.sidebar.title("UPLOAD YOUR IMAGE HERE")
uploaded_image = st.sidebar.file_uploader("HERE", type=["jpg", "jpeg", "png"])

if uploaded_image:
    image = Image.open(uploaded_image)
    st.sidebar.subheader("UPLOADED IMAGE")
    st.sidebar.image(image)

# Create main page
st.title(":orange[STRUCTURAL DEFECT DETECTION] : :blue[AI POWERED STRUCTURAL DEFECT IDENTIFIER]")

tip = '''To use the application follow the steps below:
 * Upload the image
 * Click on the generate summary
 * Click download to save the report generated'''
st.write(tip)

# User inputs
rep_title = st.text_input("ENTER THE TITLE OF THE REPORT")
rep_by = st.text_input("ENTER THE NAME OF THE REPORT BY")
rep_for = st.text_input("ENTER THE NAME OF THE REPORT FOR")
rep_date = st.date_input("ENTER THE DATE OF THE REPORT")

# Prompt for the model
prompt = f'''Assume you are a structural engineer. The user has provided an image
of a structure. You need to identify the structural defects in the image and generate
a report. The report should contain the following:

* Report Title: {rep_title}  
* Report By: {rep_by}  
* Report For: {rep_for}  
* Date of Report Generation: {rep_date}


* Identify and classify the defects (e.g., crack, spalling, corrosion, honeycombing, etc.)
* There could be more than one defect in the image. Identify all separately.
* For each defect, provide a short description and potential impact.
* Measure severity (low, medium, high) + inevitable/avoidable.
* Mention time before defect leads to permanent damage.
* Provide short-term & long-term solutions with estimated cost/time.
* Precautionary measures to avoid such defects in future.
* The report should be in Word/text format.
* Use bullet points and tables where possible.
* Make sure the report does not exceed 3 pages.
'''
if st.button("GENERATE REPORT"):
    if uploaded_image is None:
        st.warning("Please upload an image to generate the report.")
    else:
        with st.spinner("Generating report..."):
            response = model.generate_content([prompt, image], generation_config={'temperature': 1})
            
            # Report header
            st.subheader("REPORT")
            st.text(f"""
Report Title: {rep_title}
Report By: {rep_by}
Report For: {rep_for}
Date of Report Generation: {rep_date}
""")

            # AI response
            st.write(response.text)

        # Save report (with proper newlines) to text file
        report_text = f"""
Report Title: {rep_title}
Report By: {rep_by}
Report For: {rep_for}
Date of Report Generation: {rep_date}

{response.text}
"""
        with open("structural_defect_report.txt", "w", encoding="utf-8") as file:
            file.write(report_text)

        # Provide download button
        with open("structural_defect_report.txt", "rb") as file:
            btn = st.download_button(
                label="DOWNLOAD REPORT",
                data=file,
                file_name="structural_defect_report.txt",
                mime="text/plain"
            )
