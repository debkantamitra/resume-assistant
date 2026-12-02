from resume_assistant.llm.llm_file_assistant import run_assistant

response = run_assistant(
    "Read all PDF resumes and summarize each candidate."
)

print(response)