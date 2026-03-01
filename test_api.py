import sys
import os
import requests

# Test the running server
BASE_URL = "http://127.0.0.1:8000"

def test_health():
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Health check: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"Health check failed: {e}")

def test_upload_and_query():
    user_id = "test_123"
    # Find a PDF to upload
    temp_dir = "data/temp"
    pdfs = [f for f in os.listdir(temp_dir) if f.endswith(".pdf")] if os.path.exists(temp_dir) else []
    
    if not pdfs:
        print("No PDFs found in data/temp to test with.")
        return

    pdf_to_upload = os.path.join(temp_dir, pdfs[0])
    print(f"Uploading {pdf_to_upload}...")
    
    try:
        with open(pdf_to_upload, "rb") as f:
            files = {"file": (os.path.basename(pdf_to_upload), f, "application/pdf")}
            response = requests.post(f"{BASE_URL}/upload?user_id={user_id}", files=files)
            print(f"Upload response: {response.status_code} - {response.json()}")
            
        if response.status_code == 200:
            question = "What is this document about?"
            print(f"Querying: {question}")
            query_response = requests.get(f"{BASE_URL}/query?user_id={user_id}&question={question}")
            print(f"Query response: {query_response.status_code} - {query_response.json()}")
    except Exception as e:
        print(f"Test failed: {e}")

if __name__ == "__main__":
    test_health()
    test_upload_and_query()
