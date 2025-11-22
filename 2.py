import streamlit as st
from PIL import Image
from langchain_docling import DoclingLoader
from langchain_docling.loader import ExportType
from schema import Profile
from config import settings
from langchain_google_genai import ChatGoogleGenerativeAI
import json, os
import pandas as pd

def main() -> None:
    
    icon = Image.open("D:/VRNeXGen/langchain/project_vrnexgen/logo.png")

    st.set_page_config(
        page_title="VRNeXGen",
        page_icon=icon,
        layout="centered"
    )

    st.markdown(
        """
        <h1 style='font-size: 46px; display: flex; align-items: center;'>
            <span style='color:#800000;'>VR</span>NeXGen
        </h1>
        <h8>Modernize 🔺 Automate 🔺 Innovate</h8>
        </style>
        """,
        unsafe_allow_html=True
    )
    
    
    uploaded_file = st.file_uploader("Choose a file")
    if uploaded_file:
        st.success("Resume Uploaded")      
     
        if st.button("Convert"):
            with st.spinner("Extracting Information", show_time = True):
                temp_path = f"temp_{uploaded_file.name}"
                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.read())

                loader = DoclingLoader(file_path = temp_path, export_type = ExportType.MARKDOWN)
                docs = loader.load()
                resume_text = docs[0].page_content
            
            with st.spinner("Generating Insights", show_time = True):    
                llm = ChatGoogleGenerativeAI(
                model = "gemini-2.5-flash-lite",
                temperature = 0,
                google_api_key = settings.google_api_key,
                )

                structured_llm = llm.with_structured_output(
                    schema = Profile
                )

                response = structured_llm.invoke(
                    resume_text
                )
            st.json(response.model_dump_json(indent = 5))
            
            os.remove(temp_path)
            
            data = response.model_dump()
            df = pd.DataFrame([data])  # wrap in list for single record
            csv_file = "form.csv"

            if os.path.exists(csv_file):
                df.to_csv(csv_file, mode = 'a', header = False, index = False)
                
            if not df[df["email_id"] == data["email_id"]].empty:
                return f"Email {data['email_id']} has already exists."

                    

            @st.dialog("Email Id ")
            def email_overwrite(resume):
                st.write(f"You voted for {st.session_state.email_overwrite['resume']}")
                if st.button("Overwrite"):
                    st.session_state.email_overwrite = {"resume": resume}
                    st.rerun()

            if "email_id" not in st.session_state:
                st.write("Create this resumw as new")
                if st.button("Overwrite"):
                    email_overwrite(response.model_dump_json(indent = 5))
                if st.button("new content"):
                    email_overwrite(response.model_dump_json(indent = 5))
            else:
                f"You voted for {st.session_state.email_overwrite['resume']}"

        
                
                # df.to_csv(csv_file, mode='a', header=not os.path.exists(csv_file), index=False)

            st.success("✅ Resume data successfully saved to resume_output.csv")

            

if __name__ == "__main__":
    main()













# import streamlit as st
# from PIL import Image
# from langchain_docling import DoclingLoader
# from langchain_docling.loader import ExportType
# from schema import Profile
# from config import settings
# from langchain_google_genai import ChatGoogleGenerativeAI
# import os, time
# import pandas as pd

# icon = Image.open("D:/VRNeXGen/langchain/project_vrnexgen/logo.png")

# st.set_page_config(
#     page_title = "VRNeXGen",
#     page_icon = icon,
#     layout = "wide",
# )

# st.markdown(
#     """
#     <h1 style='font-size: 46px; display: flex; align-items: center;'>
#         <span style='color:#800000;'>VR</span>NeXGen
#     </h1>
#     <h8>Modernize 🔺 Automate 🔺 Innovate</h8>
#     """,
#     unsafe_allow_html = True
# )

# st.markdown("""
# <style>
# .box {
#     padding: 18px;
#     border-radius: 12px;
#     margin: 15px 0;
#     background: #f1f5f9;
#     border-left: 5px solid #2563eb;
#     box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
# }
# .title {
#     font-size: 22px;
#     font-weight: 600;
#     margin-bottom: 6px;
# }
# </style>
# """, unsafe_allow_html=True)



# @st.dialog("Duplicate Email Found")
# def show_overwrite_dialog(email, data, csv_file):
#     st.write(f"An entry with email **{email}** already exists in the database.")
#     st.write("What would you like to do?")

#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("Overwrite Existing"):
#             df = pd.read_csv(csv_file)
#             df = df[df["email_id"] != email]  # remove old
#             df_new = pd.DataFrame([data])
#             df = pd.concat([df, df_new], ignore_index=True)
#             df.to_csv(csv_file, index = False)
#             st.success(f"Your resume for {email} has been overwritten successfully!")
#             st.rerun()

#     with col2:
#         if st.button("Cancel"):
#             # df_new = pd.DataFrame([data])  
#             df = pd.read_csv(csv_file)
#             st.warning("The current process has been cancelled.")
#             st.rerun()
                
# tab1, tab2, tab3 = st.tabs(["📃Resume Upload", "📋Filter Resume", "👩🏻‍💻Manual Upload"])

# with tab1:
#     uploaded_file = st.file_uploader("Choose a file")
#     if uploaded_file:
#         st.success("📄Resume Uploaded")

#         if st.button("Convert"):
#             with st.spinner("Extracting Information..."):
#                 temp_path = f"temp_{uploaded_file.name}"
#                 with open(temp_path, "wb") as f:
#                     f.write(uploaded_file.read())

#                 loader = DoclingLoader(file_path=temp_path, export_type=ExportType.MARKDOWN)
#                 docs = loader.load()
#                 resume_text = docs[0].page_content

#             with st.spinner("Generating Insights..."):
#                 llm = ChatGoogleGenerativeAI(
#                     model = "gemini-2.5-flash-lite",
#                     temperature = 0,
#                     google_api_key = settings.google_api_key,
#                 )

#                 structured_llm = llm.with_structured_output(
#                     schema = Profile
#                 )
#                 response = structured_llm.invoke(
#                     resume_text
#                 )

#             # st.json(response.model_dump_json(indent = 5 ))

#             data = response.model_dump()

#             st.markdown(f"""
#             <div class="box">
#                 <div class="title">👤 Personal Details</div>
#                 <p><b>Name:</b> {data.get('fullname')}</p>
#                 <p><b>Email:</b> {data.get('email_id')}</p>
#                 <p><b>Phone:</b> {data.get('phone_number')}</p>
#                 <p><b>Designation:</b> {data.get('designation')}</p>
#                 <p><b>Current Location:</b> {data.get('current_location')}</p>
#             </div>
#             """, unsafe_allow_html=True)

#             st.markdown(f"""
#             <div class="box">
#                 <div class="title">💻 Skills</div>
                        
#             <div class="box">
#                 <div class="title">💻 Technical Skills</div>
                    
#             <div class="box">
#                 <div class="title">💻 Programming Languages</div>
#                     {"".join([f"<span style='background:#e0e7ff;padding:6px 12px;margin:4px;border-radius:8px;display:inline-block;'>{lang}</span>"
#                     for lang in data["technical_skills"][0]["programming_languages"]])}
#                 </div>
                    
#             <div class="box">
#                 <div class="title">💻 Libraries or Frameworks</div>
#                     {"".join([f"<span style='background:#e0e7ff;padding:6px 12px;margin:4px;border-radius:8px;display:inline-block;'>{lang}</span>"
#                     for lang in data["technical_skills"][0]["libraries_or_frameworks"]])}
#                 </div>
            
#             <div class="box">
#                 <div class="title">💻 Other Tools</div>
#                     {"".join([f"<span style='background:#e0e7ff;padding:6px 12px;margin:4px;border-radius:8px;display:inline-block;'>{lang}</span>"
#                     for lang in data["technical_skills"][0]["other_tools"]])}
#                 </div>
#             </div>
            
#             <div class="box">
#                 <div class="title">💻 Interpersonal Skills</div>
#                     {"".join([f"<span style='background:#e0e7ff;padding:6px 12px;margin:4px;border-radius:8px;display:inline-block;'>{lang}</span>"
#                     for lang in data["interpersonal_skills"]])}
#                 </div>
#             </div>
#                 """, 
#                 unsafe_allow_html=True)
            
            
#             st.markdown(f"""
#             <div class="box">
#                 <div class="title">👩🏻‍💻 Working Details</div>
#                 <p><b>Year of Experience:</b> {data.get('year_of_experience')}</p>
#                 <p><b>Current CTC:</b> {data.get('current_ctc')}</p>
#                 <p><b>Current Company:</b> {data.get('current_company')}</p>
#                 <p><b>Expected CTC:</b> {data.get('expected_ctc')}</p>
#             </div>
#             """, unsafe_allow_html=True)
            
#             st.markdown(f"""
#             <div class="box">
#                 <div class="title">🌐 Links</div>
#                 <p><b>LinkedIn URL:</b> {data.get('linkedin_url')}</p>
#                 <p><b>GitHub URL:</b> {data.get('github_url')}</p>
#             </div>
#             """, unsafe_allow_html=True)

#             st.markdown(f"""
#             <div class="box">
#                 <div class="title">📄 Certifications</div>
#                 <p><b>Certifications:</b> {data.get('certifications')}</p>
#             </div>
#             """, unsafe_allow_html=True)

#             st.markdown(f"""
#             <div class="box">
#                 <div class="title">📃 Summary</div>
#                 <p><b>Summary:</b> {data.get('summary')}</p>
#             </div>
#             """, unsafe_allow_html=True)
  
#             st.markdown(f"""
#             <div class="box">
#                 <div class="title">👩‍💻 Portfolio </div>
#                 <p><b>Portfolio Project URL:</b> {data.get('portfolio_project_url')}</p>
#             </div>
#             """, unsafe_allow_html=True)
            
            
#             st.session_state["resume_data"] = data
#             os.remove(temp_path)

#     if "resume_data" in st.session_state:
#         if st.button("Save"):
#             data = st.session_state["resume_data"]
            
#             tech = data.get("technical_skills", [])
#             if isinstance(tech, list) and len(tech) > 0:
#                 tech = tech[0]  # take first dict from list
#             else:
#                 tech = {}

#             prog_langs = tech.get("programming_languages", []) or []
#             frameworks = tech.get("libraries_or_frameworks", []) or []
#             tools = tech.get("other_tools", []) or []

#             data["skills"] = list(set(prog_langs + frameworks + tools))
                        
#             df_new = pd.DataFrame([data])
#             csv_file = "form.csv"
            
#             if os.path.exists(csv_file):
#                 df = pd.read_csv(csv_file)

#                 # Check if email exists
#                 if not df[df['email_id'] == data['email_id']].empty:
#                     # Trigger the dialog box
#                     show_overwrite_dialog(data['email_id'], data, csv_file)
#                 else:
#                     df_new.to_csv(csv_file, mode = 'a', header = False, index = False)
#                     st.success("📄Resume data successfully saved")
#             # else:
#             #     df_new.to_csv(csv_file, index = False)
#             #     st.success("📄Resume data successfully saved")

              
