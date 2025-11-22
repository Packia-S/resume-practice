import streamlit as st
import pandas as pd
import os




with st.form("my_form", clear_on_submit=True):
    st.write("Resume details")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fullname = st.text_input("Fullname*:")
        email_id = st.text_input("Email ID*:")
        designation = st.text_input("Designation:")
        libraries_or_framework = st.text_area("Libraries or Frameworks:")
        interpersonal_skills = st.text_area("Interpersonal Skills:")
        current_ctc = st.text_input("Current CTC:")
        expected_ctc = st.text_input("Expected CTC:")
        github_url = st.text_input("GitHub URL:")
        summary = st.text_area("Summary:")
            
    with col2:
        phone_number = st.text_input("Phone Number*:")
        current_location = st.text_input("Current Location:")
        programming_languages = st.text_area("Programming Languages*:")
        other_tools = st.text_area("Other Tools:")
        year_of_experience = st.text_input("Year Of Experience:")
        current_company = st.text_input("Current Company:")
        linkedin_url = st.text_input("LinkedIn URL:")
        portfolio_project_urls = st.text_input("Portfolio Project URL:")
        certifications = st.text_area("Certifications:")

    # Submit button
    submit = st.form_submit_button("Submit")

    if submit:
        if not all([fullname, phone_number, email_id, programming_languages]):
            st.error("Fill all the details")
        else:
            csv_file = "resume_output.csv"

            if os.path.exists(csv_file):
                df = pd.read_csv(csv_file)
            else:
                df = pd.DataFrame(
                    columns=[
                        "fullname",
                        "email_id", 
                        "phone_number", 
                        "current_location", 
                        "designation", 
                        "technical_skills", 
                        "interpersonal_skills", 
                        "year_of_experience", 
                        "current_ctc",
                        "current_company", 
                        "expected_ctc", 
                        "linkedin_url", 
                        "github_url",
                        "portfolio_project_urls",
                        "summary",
                        "certifications", 
                        "skills"
                    ]
                )

            # Clean up and split all skills properly
            all_skills = []
            for skill_group in [programming_languages, libraries_or_framework, other_tools]:
                if skill_group:
                    for s in skill_group.split(","):
                        if s.strip():
                            all_skills.extend([s.strip()])
            skills_str = str(all_skills)

            new_data = {
                "fullname": fullname,
                "phone_number": phone_number,
                "email_id": email_id,
                "current_location": current_location,
                "designation": designation,
                "technical_skills": [{
                    "programming_languages": programming_languages,
                    "libraries_or_framework": libraries_or_framework,
                    "other_tools": other_tools
                }],
                "interpersonal_skills": [interpersonal_skills],
                "year_of_experience": year_of_experience,
                "current_ctc": current_ctc,
                "current_company": current_company,
                "expected_ctc": expected_ctc,
                "linkedin_url": linkedin_url,
                "github_url": github_url,
                "summary": summary,
                "portfolio_project_urls": [portfolio_project_urls],
                "certifications": [certifications],
                "skills": skills_str
            }

            # ✅ Check for duplicate email before saving
            if not df[df["email_id"] == email_id].empty:
                st.warning(f"Email '{email_id}' already exists. Overwriting record...")
                df = df[df["email_id"] != email_id]

            # ✅ Always append and save, even after overwrite
            df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
            df.to_csv(csv_file, index=False)

            st.success("✅ Your data has been submitted successfully.")




    

    # with st.form("my_form", clear_on_submit = True):
    #     st.write("Resume details")
        
    #     col1, col2 = st.columns(2)
        
    #     with col1:
    #         fullname = st.text_input("Fullname:")
    #         email_id = st.text_input("Email ID:")
    #         designation = st.text_input("Designation:")
    #         libraries_or_framework = st.text_area("Libraries or Frameworks:")
    #         interpersonal_skills = st.text_area("Interpersonal Skills:")
    #         current_ctc = st.text_input("Current CTC:")
    #         expected_ctc = st.text_input("Expected CTC:")
    #         github_url = st.text_input("GitHub URL:")
    #         summary = st.text_area("summary:")
                
    #     with col2:
    #         phone_number = st.text_input("Phone Number:")
    #         current_location = st.text_input("Current Location:")
    #         programming_languages = st.text_area("Programming Languages:")
    #         other_tools = st.text_area("Other Tools:")
    #         year_of_experience = st.text_input("Year Of Experience:")
    #         current_company = st.text_input("Current Company:")
    #         linkedin_url = st.text_input("LinkedIn URL:")
    #         portfolio_project_urls = st.text_input("Portfolio Project URL:")
    #         certifications = st.text_area("Certifications:")

    #     # Every form must have a submit button.
    #     submit = st.form_submit_button("Submit")
    #     if submit:
    #         csv_file = "resume_output.csv"
            
    #         if os.path.exists(csv_file):
    #             df =  pd.read_csv(csv_file)
    #         else:
    #             df =  pd.DataFrame(
    #                 columns = [
    #                     "fullname",
    #                     "email_id", 
    #                     "phone_number", 
    #                     "current_location", 
    #                     "designation", 
    #                     "technical_skills", 
    #                     "interpersonal_skills", 
    #                     "year_of_experience", 
    #                     "current_ctc",
    #                     "current_company", 
    #                     "expected_ctc", 
    #                     "linkedin_url", 
    #                     "github_url",
    #                     "portfolio_project_urls",
    #                     "summary",
    #                     "certifications", 
    #                     "skills"
    #                 ]
    #             )
            
    #         new_data = {
    #             "fullname": fullname,
    #             "phone_number": phone_number,
    #             "email_id": email_id,
    #             "current_location": current_location,
    #             "designation": designation,
    #             "technical_skills": [{"programming_languages: {[programming_languages]}, libraries_or_framework: {[libraries_or_framework]}, other_tools: {[other_tools]}"}], 
    #             "interpersonal_skills": [interpersonal_skills],
    #             "year_of_experience": year_of_experience,
    #             "current_ctc": current_ctc,
    #             "current_company": current_company,
    #             "expected_ctc": expected_ctc,
    #             "linkedin_url": linkedin_url,
    #             "github_url": github_url,
    #             "summary": summary,
    #             "portfolio_project_urls": [portfolio_project_urls],
    #             "certifications": [certifications], 
    #             "skills": [programming_languages, libraries_or_framework, other_tools]
    #         }
            
                               
    #         # check for duplicate email before saving
    #         if not df[df["email_id"] == email_id].empty:
    #             st.warning(f"Email '{email_id}' already exists. Overwriting record...")
    #             df = df[df["email_id"] != email_id]
    #         else:
    #             # append and save
    #             df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
    #             df.to_csv(csv_file, index=False)

    #             st.success("✅ Your data has been submitted successfully.")
            
         
         
         
         
         
