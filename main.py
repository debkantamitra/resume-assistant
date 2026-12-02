
from resume_assistant.llm.llm_file_assistant import run_assistant


def main():
    """Run the interactive resume assistant."""

    print("=" * 50)
    print("AI Resume Assistant")
    print("Type 'exit' or 'quit' to close the application.")
    print("=" * 50)

    while True:
        try:
            user_message = input("\nYou: ").strip()

            if user_message.lower() in {"exit", "quit"}:
                print("Goodbye!")
                break

            if not user_message:
                continue

            print("\nProcessing...")

            response = run_assistant(user_message)

            print(f"\nAssistant: {response}")

        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()
