from dotenv import load_dotenv  # pyright: ignore[reportMissingImports]
import os
load_dotenv()

def main():
    print("Hello from lang-chain!")
    print(os.getenv("OPENAI_API_KEY"))


if __name__ == "__main__":
    main()
