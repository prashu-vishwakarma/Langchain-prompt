from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=os.path.join(os.getcwd(), ".env"))

print(os.getenv("HUGGINGFACEHUB_API_TOKEN"))