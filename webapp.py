import streamlit as st
import google.generativeai as genai
from PIL import Image
import datetime as dt
import os

#Configure the model
key=os.getenv('GOOGLE_API_KEY')
genai.configure(api_key=key)
model= genai.GenerativeModel('gemini-2.5-flash-lite')

#upload and show image
st.sidebar.title("UPLOAD YOUR IMAGE HERE")
uploaded_image = st.sidebar.file_uploader("HERE", type=["jpg", "jpeg", "png"])

if uploaded_image:
    image =Image.open(uploaded_image)
    st.sidebar.subheader("UPLOADED IMAGE")
    st.sidebar.image(image)

#Create main page
st.title(":orange[STRUCTURAL DEFECT DETECTION] : :blue[AI POWERED STRUCTURAL DEFECT IDENTIFIER]")
tips='''To use the applicaton follow the steps below:
* Upload the image
* Click on the button to generate summary
* Click download to save the report generated'''
st.write(tips)

rep_title = st.text_input("Report Title:",None)
prep_by = st.text_input("Report Prepared By:",None)
prep_for = st.text_input("Report Prepared For:",None)



prompt=f'''
Assume you are a structural engineer.The user has provided an image
of a structure. You need to identify the structural defect in the image and generate
a report. The report should contain the following:

It should with the title, prepared by and prepared for details. Provided by user. also use
{rep_title} as title, {prep_by} as prepared by, {prep_for} as prepared for the same.
also mention the current date from {dt.datetime.now().date()}.

* Identify and classify the defect for eg: crack, spalling,corrosion ,honeycombing, etc.
* There could name than one defect in the image. Identify all the defects seperately.
* For each defect identified,provide a shot description of the defect and its potential impact on the structure.
* For each measure the severity of the defect as low,medium or high.Also mention if the defect is inevitable or avoidable.
* Also mention the time before this defect leads to permanent damage to the structure.
* Provide a short term and long term solutions along with their estimated cost and time to implement.
* What precautionary measures can be taken to avoid such defects in the future.
* The report generated should be in the word format.
* Show the data in bullet points and tabular format wherever possible.
* Make sure that the report does not exceeds 3 pages.'''


if st.button('Generate Report'):
    if uploaded_image is None:
        st.warning("Please upload an image first.")
    else:
        with st.spinner('Generating Report...'):
            response=model.generate_content([prompt,image],generation_config={"temperature":1})
            st.write(response.text)

        st.download_button(
            label="Download Report",
            data=response.text,
            file_name="structural_defect_report.txt",
            mime="text/plain"
        )    
              
