from resume_assistant.llm.llm_file_assistant import run_assistant

response = run_assistant(
    "List all PDF resumes inside the data/resumes directory."
)

print("\nASSISTANT RESPONSE:")
print(response)
