from fpdf import FPDF
import os

os.makedirs("sample_resumes", exist_ok=True)

resumes = [
    ("Alice Chen", "Data Analyst", "Python, SQL, Tableau, A/B testing, Excel",
     "FinCorp, 2022-now: Built sales dashboards."),
    ("Bob Lee", "Frontend Dev", "React, JavaScript, HTML, CSS, Vue",
     "WebStudio, 2021-now: Developed component library."),
    ("Carol Tan", "AI Engineer", "Python, TensorFlow, LLMs, LangChain, AWS",
     "AI Startup, 2023-now: Built RAG pipelines."),
    ("David Kim", "DevOps", "Docker, Kubernetes, CI/CD, AWS, Linux",
     "CloudTech, 2020-now: Managed k8s clusters."),
    ("Emma Watson", "UX Designer", "Figma, User Research, Prototyping, Usability",
     "DesignAgency, 2022-now: Redesigned mobile app.")
]

for name, title, skills, exp in resumes:
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Resume: {name}", ln=1)
    pdf.cell(200, 10, txt=f"Headline: {title}", ln=1)
    pdf.cell(200, 10, txt=f"Skills: {skills}", ln=1)
    pdf.multi_cell(0, 10, txt=f"Experience: {exp}")
    filename = f"sample_resumes/{name.lower().replace(' ', '_')}.pdf"
    pdf.output(filename)
