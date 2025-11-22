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
            csv_file = "resume_output.csv"

            if os.path.exists(csv_file):
                df.to_csv(csv_file, mode = 'a', header = False, index = False)
                
                
                # df.to_csv(csv_file, mode='a', header=not os.path.exists(csv_file), index=False)

            st.success("✅ Resume data successfully saved to resume_output.csv")

            

if __name__ == "__main__":
    main()
    
    