# Smart Email Classifier

## 1. Project Overview

The Smart Email Classifier is an NLP-based email intelligence system designed
to automatically organize emails by topic. The broader application will
support email categorization, prioritization, and email management.

This project uses email data extracted from Gmail and prepares it for
a supervised text-classification task.

This README documents the data collection and preparation stage.
Model selection, training, evaluation, and application development
are separate project phases.

## 2. Data Sourcing

The dataset was sourced from a Gmail account using the Gmail API.

Data extraction and processing were performed in Google Colab.

The extraction collected information including:

- Message ID
- Thread ID
- Sender and recipient
- Email subject
- Date and timestamp
- Gmail labels
- Email body
- MIME structure
- Attachment metadata

A message ID identifies an individual email, while a thread ID
identifies the conversation to which an email belongs.

## 3. Email Extraction and Recovery

The extraction process produced JSONL files:

- gmail_messages_raw.jsonl
- gmail_messages_extracted.jsonl

Reported extraction and recovery statistics:

- Total unique messages recovered: 12,824
- Total validated records: 12,824
- Failed records in the reported extraction run: 0

The extraction encountered MIME types including:

- text/plain
- text/html
- multipart/alternative
- multipart/mixed
- image/jpeg
- image/png
- application/pdf

MIME describes the format and structure of email content
and attachments.

## 4. Data Cleaning

The cleaned dataset was:

gmail_messages_cleaned(1).csv

Shape: 12,808 rows × 9 columns.

The retained columns were:

1. message_id
2. thread_id
3. sender
4. recipient
5. subject
6. date
7. label_ids
8. internal_date
9. body_text

These fields were retained for email classification and
potential downstream application functionality.

## 5. Email Annotation

The annotation dataset was:

gmail_email_topic_annotations_all_12808.csv

Shape: 12,808 rows × 3 columns.

Columns:

- message_id
- thread_id
- topic_label

The annotation process was rule-assisted. Email subjects and
body content were used as primary classification evidence,
with sender information used as supporting context.

The final taxonomy contains nine categories:

1. Finance
2. Promotional & Marketing
3. Social Media
4. News & Media
5. Account & Security
6. Education & Learning
7. Service & System Notifications
8. Career & Job Opportunities
9. Others

Two records originally assigned to Personal Communication
were excluded, leaving 12,806 records.

### Category definitions

- Finance: Transactions, transfers, payments, statements,
  financial activity and market information.
- Promotional & Marketing: Advertisements, offers, discounts,
  vouchers, referral campaigns and commercial promotions.
- Social Media: Social-platform messages, tags, group activity,
  friend requests and other social interactions.
- News & Media: News, sports, entertainment and editorial content.
- Account & Security: OTPs, login verification, password resets
  and account-security notifications.
- Education & Learning: Academic notifications, research,
  courses, learning resources and educational events.
- Service & System Notifications: Operational, technical,
  subscription and automated service notifications.
- Career & Job Opportunities: Job alerts, recruitment,
  applications, internships and vacancies.
- Others: Emails that do not clearly fit another category.

## 6. Dataset Integration and Validation

The cleaned email dataset and annotation dataset were merged
using message_id.

A one-to-one merge validation was applied.

The following checks passed:

- No missing message IDs.
- No duplicate message IDs.
- No unmatched email records.
- No unmatched annotation records.
- No thread ID mismatches.

The merged dataset contained 12,808 records before the
two Personal Communication records were removed.

Final merged dataset: 12,806 records.

## 7. Annotation Review and Corrections

A stratified sample of 90 emails was reviewed, with 10 records
sampled from each category.

To preserve the original annotations:

- topic_label retained the original labels.
- topic_label_reviewed stored the reviewed labels.
- correction_log recorded the changes.

The correction log contains 383 recorded corrections.

The review identified classification errors involving
social-media notifications, promotional emails, financial
information, security codes and service notifications.

The two FirstBank fraud-awareness emails discussed during
the review were retained under Account & Security.

The annotations are rule-assisted and targeted-reviewed.
The entire dataset was not individually verified by a human.
Therefore, the labels should not be considered fully
human-verified ground truth.

## 8. Model Input Preparation

A model preparation dataframe was created with:

- message_id
- thread_id
- text
- label

The text field combines the email subject and body:

Subject: [email subject]

Body: [email body]

The target label was obtained from topic_label_reviewed.

The resulting dataset contained 12,806 records with no
missing values or duplicate message IDs.

## 9. Dataset Splitting

The dataset was divided into training, validation and test sets.

StratifiedGroupKFold from scikit-learn was used to preserve
category proportions while keeping emails from the same
conversation thread in the same split.

Final split sizes:

| Dataset | Records |
|---|---:|
| Training | 7,754 |
| Validation | 2,533 |
| Testing | 2,519 |
| Total | 12,806 |

Thread-overlap validation:

- Training vs Validation: 0
- Training vs Testing: 0
- Validation vs Testing: 0

This prevents emails belonging to the same conversation
from appearing in different splits.

## 10. Final Category Distribution

| Category | Records |
|---|---:|
| Social Media | 5,524 |
| Finance | 2,081 |
| Education & Learning | 1,719 |
| Others | 1,606 |
| News & Media | 448 |
| Promotional & Marketing | 445 |
| Account & Security | 387 |
| Service & System Notifications | 334 |
| Career & Job Opportunities | 262 |
| Total | 12,806 |

The dataset is imbalanced, with Social Media representing
the largest category and Career & Job Opportunities
representing the smallest.

The implications of class imbalance will be considered
during model development.

## 11. Data Directory

The three dataset splits were saved under:

Email_Training_Data/processed/annotated_data/

Files:

- train.csv
- validation.csv
- test.csv

Each file contains message_id, thread_id, text and label.

The original email data and working data-preparation notebook
are kept outside the public GitHub repository because they
contain personal email information.

## 12. Limitations

- The dataset originates from one Gmail account.
- The annotation process was rule-assisted.
- Not every email was individually human-reviewed.
- Some emails may be ambiguous or difficult to classify.
- The dataset has an imbalanced category distribution.
- Results from this dataset may not generalize to all email users.

Email messages can contain personal and confidential information.
Raw email content and identifiable records must not be published
in a public repository.

## 13. Project Status

### Completed

- Gmail data extraction
- Data recovery and validation
- Data cleaning
- Topic taxonomy definition
- Rule-assisted annotation
- Annotation review and correction
- Dataset merging
- Model input preparation
- Thread-aware train/validation/test splitting

### Upcoming

- Pretrained Transformer selection
- Tokenization strategy
- Training strategy
- Model fine-tuning
- Model evaluation
- Model packaging and application integration

The training strategy and model selection have deliberately
been left for the next project phase.
