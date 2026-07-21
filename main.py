def main():
    from dotenv import load_dotenv
    import os

    load_dotenv()

    database_url = os.environ["DATABASE_URL"]


if __name__ == "__main__":
    main()
