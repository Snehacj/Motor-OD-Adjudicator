from app.config import settings


def main():
    print("=" * 50)
    print("Motor OD Claim Adjudicator")
    print("=" * 50)

    print(f"Environment : {settings.app_env}")
    print(f"Log Level   : {settings.log_level}")
    print(f"LangSmith   : {settings.langsmith_project}")

    print("\nProject configuration loaded successfully!")


if __name__ == "__main__":
    main()