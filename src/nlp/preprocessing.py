import re
import html
import pandas as pd
import emoji

from bs4 import BeautifulSoup

# Preprocessing functions for text data
def clean_text(text):
    # detect and remove replace NA values with empty string
    if pd.isna(text):
        return ""
    else:
        text = str(text)

    #1. Decode HTML entities
    text = html.unescape(text)

    #2. Remove HTML tags while preserving the text separators
    soup = BeautifulSoup(text, "html.parser")
    text = soup.get_text(separator=" ")

    #3. Perserve readable text in Markdown links, remove link destinations
    text = re.sub(
        r'\[([^\]]+)\]\([^)]+\)',
    r'\1',
    text
    )

    #4. Remove remaining URls, including mailto links
    url_pattern = r'(?i)\b(?:https?://|www\.|mailto:)\S+'
    text = re.sub(url_pattern, " ", text)

    #5. Remove emojis
    text = emoji.replace_emoji(text, replace="")

    #6. Mask OTPs and verification codes
    otp_pattern = (
         r'(?i)\b(?:OTP|one[- ]time password|one[- ]time passcode|'
         r'passcode|verification code|security code|'
         r'authentication code)'
         r'\s*(?:is|:|=|-)?\s*\d{4,8}\b'

    )

    text = re.sub(
        otp_pattern,
        lambda m: re.sub(r'\d{4,8}$', '[OTP]', m.group()),
        text
    )

    #7. Mask account numbers when explicitly identified
    account_pattern = (
        r'(?i)\b(?:account number|account no\.?|'
    r'acct number|acct no\.?)'
    r'\s*(?:is|:|=|-)?\s*[\d-]{6,20}\b'
    )

    text = re.sub(
        account_pattern,
        lambda m: re.sub(r'[\d-]+$', '[ACCOUNT_NUMBER]', m.group()),
        text
    )

    #8. Mask transaction references when explicitly identified
    transaction_pattern = (
         r'(?i)\b(?:transaction reference|transaction ref|'
         r'transaction ID|reference number|reference no\.?|'
         r'transaction number)'
         r'\s*(?:is|:|=|-)?\s*[A-Z0-9-]{6,30}\b'
    )

    text = re.sub(
        transaction_pattern,
        lambda m: re.sub(
            r'[A-Z0-9-]{6,30}$',
            '[TRANSACTION_ID]',
            m.group(),
            flags=re.IGNORECASE
        ),
        text
    )

    #9. Mask email addresses
    email_pattern = ( r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b')
    text = re.sub(email_pattern, '[EMAIL_ADDRESS]', text)

    # 10. Mask explicitly labelled phone numbers
    labelled_phone_pattern = (
        r'(?i)\b(?:phone|mobile|telephone|tel)\s*(?:number)?'
        r'\s*(?:is|:|=|-)?\s*\+?[\d\s().-]{8,}\d'
    )

    text = re.sub(
        labelled_phone_pattern,
        '[PHONE]',
        text
    )

    # 11. Mask international phone numbers beginning with +
    international_phone_pattern = (
        r'(?<!\w)\+\d{1,3}[\s.-]?\d(?:[\s().-]*\d){7,12}(?!\w)'
    )

    text = re.sub(
        international_phone_pattern,
        '[PHONE]',
        text
    )

    # 12. Remove unwanted control characters
    text = re.sub(
        r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]',
        ' ',
        text
    )

    # 13. Normalize whitespace
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'\n\s*\n+', '\n\n', text)

    return text.strip()


# Prepare text and subject columns for NLP tasks
def prepare_email_text(subject, body):

    clean_subject = clean_text(subject)
    clean_body = clean_text(body)

    email_text = f"Subject: {clean_subject}\n\nBody: {clean_body}"

    return email_text