
import os
from pathlib import Path

from huggingface_hub import snapshot_download
from zipfile import ZipFile
from config import get_settings


def download_arabic_legal_documents():
    
    settings = get_settings()
    save_path: Path = Path("./data/arabic-legal-documents-data")
    repo_id = "bakrianoo/arabic-legal-documents-ocr-1.0"
    
    # downloading only the dataset "only `/data` directory" from repo
    dataset_path = save_path / 'data'
    if not os.listdir(dataset_path):
        snapshot_download(
            repo_id=repo_id,
            repo_type="model",
            allow_patterns=["data/**"],
            local_dir=save_path,
        )
    
    # unzipping the dataset images
    zip_files_paths = list(dataset_path.glob('*.zip'))
    upzipped_dataset_path = dataset_path / 'images'
    for zip_file_path in zip_files_paths:
        filename = zip_file_path.stem
        unzipped_file_path = upzipped_dataset_path / filename
        
        if not unzipped_file_path.exists() or not any(unzipped_file_path.iterdir()):
            with ZipFile(zip_file_path, 'r') as zip_file:
                zip_file.extractall(unzipped_file_path)

    print("Downloaded and extracteded dataset from repo 'arabic-legal-documents-ocr' by 'bakrianoo' successfully.")
    
    
    
def main():
    download_arabic_legal_documents()
    
    
if __name__ == "__main__":
    main()
