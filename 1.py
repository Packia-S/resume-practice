from pydantic import BaseModel, Field, EmailStr
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic_settings import BaseSettings
from langchain_docling import DoclingLoader
from langchain_docling.loader import ExportType

class Settings(BaseSettings): 

    google_api_key: str

    langsmith_api_key: str
    langsmith_endpoint: str
    langsmith_tracing: bool
    langsmith_project: str

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
print("API Keys loaded succesfully.")


FILE_PATH = "D:/VRNeXGen/resume/Packialakshmi_Resume.pdf"

loader = DoclingLoader(file_path = FILE_PATH, export_type = ExportType.MARKDOWN)
docs = loader.load()
from IPython.display import Markdown
Markdown(docs[0].page_content)


class TechicalSkill(BaseModel):
    """
        Schema for technical skills with proficiency levels.
    """
    programming_languages: list[str | None] = Field(description = "List of programming languages known by the person, The Programming Language name should be official name for example. python, PYTHON, The Official spelling is Python.")
    libraries_or_frameworks: list[str | None] = Field(description = "List of libraries and frameworks known by the person, The Library or Framework name should be official name for example. streamlit, STREAMLIT, The Official spelling is Streamlit.")
    other_tools: list[str | None] = Field(description = "List of other tools known by the person, The Tool name should be official name for example. jupyter notebook, JUPYTER NOTEBOOK, The Official spelling is Jupyter Notebook.")


class Profile(BaseModel):
    """ 
        Schema for a person's professional profile.     
    """
    fullname: str = Field(description = "Full name of the person")
    email_id : EmailStr = Field(description = "Email ID of the person")
    phone_number: str | int = Field(description = "Phone number of the person")
    current_location: str = Field(description = "Current location of the person")
    designation: str = Field(description = "Current designation of the person")
    technical_skills: list[TechicalSkill] = Field(description = "List of technical skills of the person, The technical name should be official name for example. python, PYTHON, The Official spelling is Python.")
    interpersonal_skills: list[str] = Field(description = "List of interpersonal skills of the person")
    year_of_experience: float = Field(description = "Total years of experience of the person if he is a fresher 0")
    current_ctc: float | None = Field(description = "Current CTC of the person")
    current_company: str = Field(description = "Current company of the person")
    expected_ctc: float | None = Field(description = "Expected CTC of the person")
    linkedin_url: str | None = Field(description = "LinkedIn profile URL of the person")
    github_url: str | None = Field(description = "GitHub profile URL of the person")
    summary: str = Field(description = "A brief summary about the person")
    certifications: list[str] = Field(description = "List of certifications achieved by the person")
    portfolio_project_urls: list[str] = Field(description = "List of portfolio project URLs of the person")

llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash-lite",
    temperature = 0,
    google_api_key = settings.google_api_key,
)

structured_llm = llm.with_structured_output(
    schema = Profile
)

res = structured_llm.invoke(docs[0].page_content)
print(res.model_dump_json(indent = 5))
