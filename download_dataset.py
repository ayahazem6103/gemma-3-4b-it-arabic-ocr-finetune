
from huggingface_hub import snapshot_download



def download_arabic_legal_documents(save_path: str = "./data/arabic-legal-documents-data"):
    repo_id = "bakrianoo/arabic-legal-documents-ocr-1.0"
    snapshot_download(
        repo_id=repo_id,
        repo_type="model",
        allow_patterns=["data/**"],
        local_dir=save_path,
    )

    print("Download 'arabic-legal-documents-ocr' by 'bakrianoo' completed.")
    
    
    
def main():
    download_arabic_legal_documents()
    
    
if __name__ == "__main__":
    main()
