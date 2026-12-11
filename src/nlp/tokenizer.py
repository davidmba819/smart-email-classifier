from pathlib import Path
from transformers import AutoTokenizer


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Fine-tuned model directory
MODEL_PATH = BASE_DIR / "best_email_classifier_partial_finetuned"

# Tokenization configuration
MAX_LENGTH = 512  # Maximum sequence length for tokenization

# Create the tokenizer loading function
def load_tokenizer():

    tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH, local_files_only=True)
    return tokenizer

# Single-email tokenization function

def tokenize_email(tokenizer, email_text: str):
    """
    Tokenizes a single email text using the provided tokenizer.

    Args:
        tokenizer: The tokenizer to use for tokenization.
        email_text (str): The email text to tokenize.

    Returns:
        dict: A dictionary containing tokenized input IDs and attention masks.
    """

    # Check if the email text is empty or None
    if not email_text:
        raise ValueError("Email text cannot be empty.")

    # Tokenize the email text
    encoded = tokenizer(
        email_text,
        add_special_tokens=True,
        max_length=MAX_LENGTH,
        padding=False,
        truncation=True,
        return_tensors="pt"  # Return PyTorch tensors
    )
    return encoded


# Batch-email tokenization function
def tokenize_batch(tokenizer, email_texts: list[str]):
    """
    Tokenizes a batch of email texts using the provided tokenizer.

    Args:
        tokenizer: The tokenizer to use for tokenization.
        email_texts (list): A list of email texts to tokenize.

    Returns:
        dict: A dictionary containing tokenized input IDs and attention masks for the batch.
    """
    # Check if the email texts list is empty
    if not email_texts:
        raise ValueError("Email batch cannot be empty.")

    # Tokenize the batch of email texts
    encoded_batch = tokenizer(
        email_texts,
        add_special_tokens=True,
        max_length=MAX_LENGTH,
        padding=True,  # Pad to the longest sequence in the batch
        truncation=True,
        return_tensors="pt"  # Return PyTorch tensors
    )
    return encoded_batch
