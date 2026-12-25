from pathlib import Path

from config import get_settings, huggingface_login


def try_model():
    settings = get_settings()
    model_id = settings.GEMMA_MODEL_ID
    dataset_path = Path(settings.DATASET_SAVE_PATH)


def main():
    huggingface_login()


if __name__ == "__main__":
    main()
