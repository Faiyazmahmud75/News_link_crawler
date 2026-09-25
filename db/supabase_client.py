from supabase import create_client, Client
from dotenv import load_dotenv
import os

load_dotenv()

SUPABASE_URL = os.getenv("Supabase_Url")
SUPABASE_KEY = os.getenv("Supabase_Key")

def get_supabase_client() -> Client | None:
    client = create_client(SUPABASE_URL, SUPABASE_KEY)
    if client:
        print("Supbase client created")
        return client
    else:
        print("Failed to create Supabase client!")
        return None

# ==========================================
# TEST AND VERIFY THE CONNECTION 
# ==========================================
if __name__ == "__main__":
    # 1. Call the function to initialize the client
    supabase = get_supabase_client()
    
    if supabase:
        print("Testing database connection...")
        try:
            # 2. Run a dummy query to see if the database answers.
            # Replace 'your_table_name' with a real table from your DB, or use a health check.
            response = supabase.table("news_links").select("*").limit(1).execute()
            print("✅ Connection Successful! Data fetched:", response.data)
        except Exception as e:
            print("❌ Connection Failed! Error details:")
            print(e)