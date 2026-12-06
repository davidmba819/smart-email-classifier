# Smart Email Classifier

## 1. Project Overview

The Smart Email Classifier is an NLP-based email intelligence system designed to automatically organize emails by topic. The broader application will support email categorization, prioritization, and email management.

The project uses email data extracted from Gmail and applies supervised text classification to categorize incoming messages into nine predefined topics.

The project covers the following stages:

1. Gmail data extraction
2. Data cleaning and preparation
3. Email annotation and dataset validation
4. Transformer model development
5. Model evaluation
6. Model packaging and application integration

This README documents the data preparation and model-development stages completed so far.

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

A message ID identifies an individual email, while a thread ID identifies the conversation to which an email belongs.

## 3. Email Extraction and Recovery

The extraction process produced JSONL files:

- `gmail_messages_raw.jsonl`
- `gmail_messages_extracted.jsonl`

Reported extraction and recovery statistics:

- Total unique messages recovered: 12,824
- Total validated records: 12,824
- Failed records in the reported extraction run: 0

The extraction encountered MIME types including:

- `text/plain`
- `text/html`
- `multipart/alternative`
- `multipart/mixed`
- `image/jpeg`
- `image/png`
- `application/pdf`

MIME describes the format and structure of email content and attachments.

## 4. Data Cleaning

The cleaned dataset was:

`gmail_messages_cleaned(1).csv`

Shape: **12,808 rows × 9 columns**

The retained columns were:

1. `message_id`
2. `thread_id`
3. `sender`
4. `recipient`
5. `subject`
6. `date`
7. `label_ids`
8. `internal_date`
9. `body_text`

These fields were retained for email classification and potential downstream application functionality.

## 5. Email Annotation

The annotation dataset was:

`gmail_email_topic_annotations_all_12808.csv`

Shape: **12,808 rows × 3 columns**

Columns:

- `message_id`
- `thread_id`
- `topic_label`

The annotation process was rule-assisted. Email subjects and body content were used as primary classification evidence, with sender information used as supporting context.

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

Two records originally assigned to Personal Communication were excluded, leaving 12,806 records.

### Category definitions

- **Finance:** Transactions, transfers, payments, statements, financial activity and market information.
- **Promotional & Marketing:** Advertisements, offers, discounts, vouchers, referral campaigns and commercial promotions.
- **Social Media:** Social-platform messages, tags, group activity, friend requests and other social interactions.
- **News & Media:** News, sports, entertainment and editorial content.
- **Account & Security:** OTPs, login verification, password resets and account-security notifications.
- **Education & Learning:** Academic notifications, research, courses, learning resources and educational events.
- **Service & System Notifications:** Operational, technical, subscription and automated service notifications.
- **Career & Job Opportunities:** Job alerts, recruitment, applications, internships and vacancies.
- **Others:** Emails that do not clearly fit another category.

## 6. Dataset Integration and Validation

The cleaned email dataset and annotation dataset were merged using `message_id`.

A one-to-one merge validation was applied.

The following checks passed:

- No missing message IDs.
- No duplicate message IDs.
- No unmatched email records.
- No unmatched annotation records.
- No thread ID mismatches.

The merged dataset contained 12,808 records before the two Personal Communication records were removed.

Final merged dataset: **12,806 records**.

## 7. Annotation Review and Corrections

A stratified sample of 90 emails was reviewed, with 10 records sampled from each category.

To preserve the original annotations:

- `topic_label` retained the original labels.
- `topic_label_reviewed` stored the reviewed labels.
- `correction_log` recorded the changes.

The correction log contains 383 recorded corrections.

The review identified classification errors involving social-media notifications, promotional emails, financial information, security codes and service notifications.

The two FirstBank fraud-awareness emails discussed during the review were retained under Account & Security.

The annotations are rule-assisted and targeted-reviewed. The entire dataset was not individually verified by a human. Therefore, the labels should not be considered fully human-verified ground truth.

## 8. Model Input Preparation

A model preparation dataframe was created with:

- `message_id`
- `thread_id`
- `text`
- `label`

The text field combines the email subject and body:

```text
Subject: [email subject]

Body: [email body]
```

The target label was obtained from `topic_label_reviewed`.

The resulting dataset contained 12,806 records with no missing values or duplicate message IDs.

### Text preprocessing

A text-cleaning function was applied to the training, validation and test datasets.

The preprocessing included:

- HTML tag and entity removal
- URL removal
- Markdown link destination removal
- Email address masking
- Explicitly labelled OTP and account-reference masking
- Phone-number masking in supported formats
- Control-character removal
- Whitespace normalization

The cleaning was performed in memory on working copies of the datasets. The original source datasets were preserved.

## 9. Dataset Splitting

The dataset was divided into training, validation and test sets.

`StratifiedGroupKFold` from scikit-learn was used to preserve category proportions while keeping emails from the same conversation thread in the same split.

Final split sizes:

| Dataset | Records |
|---|---:|
| Training | 7,754 |
| Validation | 2,533 |
| Testing | 2,519 |
| **Total** | **12,806** |

Thread-overlap validation:

- Training vs Validation: 0
- Training vs Testing: 0
- Validation vs Testing: 0

This prevents emails belonging to the same conversation from appearing in different splits.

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
| **Total** | **12,806** |

The dataset is imbalanced, with Social Media representing the largest category and Career & Job Opportunities representing the smallest.

The largest category is approximately 21 times the size of the smallest category. This imbalance was considered during model development.

## 11. Model Development

### 11.1 Model Selection

The selected pretrained model was:

**`microsoft/MiniLM-L12-H384-uncased`**

MiniLM was selected as a compact Transformer architecture suitable for the project's computational constraints.

Model configuration:

| Property | Value |
|---|---:|
| Architecture | MiniLM / BERT-based |
| Transformer layers | 12 |
| Hidden size | 384 |
| Attention heads | 12 |
| Total parameters | 33,363,465 |
| Number of output classes | 9 |

The pretrained model was adapted for sequence classification by adding a classification head with nine output units.

The tokenizer uses an uncased WordPiece vocabulary.

### 11.2 Tokenization and Data Pipeline

The Hugging Face Transformers tokenizer was used to convert email text into model inputs.

The tokenization configuration included:

- Maximum sequence length: 512
- Truncation: enabled
- Special tokens: enabled
- Dynamic padding: applied during batching

The tokenized datasets were converted into PyTorch datasets and loaded using PyTorch DataLoaders.

The resulting batches contain:

- `input_ids`
- `attention_mask`
- `token_type_ids`
- `labels`

### 11.3 Evaluation Metrics

The following metrics were used:

- Training loss
- Validation loss
- Accuracy
- Macro F1-score

Macro F1 was treated as the primary evaluation metric because the dataset contains substantial class imbalance.

Unlike accuracy, macro F1 gives equal importance to each category when calculating the average F1-score.

The test dataset was kept separate from training and model-selection decisions.

## 12. Training Experiments

Two training experiments were conducted.

### Experiment 1: Frozen-Backbone Baseline

The entire pretrained MiniLM backbone was frozen.

Only the newly initialized classification head was trained.

This experiment established a baseline for evaluating how well the pretrained representations could support the email classification task without updating the Transformer encoder.

Test results:

| Metric | Result |
|---|---:|
| Test loss | 2.1626 |
| Accuracy | 55.78% |
| Macro F1 | 0.1508 |

The baseline performed poorly across most categories. Its classification report showed that several categories received zero precision and recall.

This indicated that training only the classification head was insufficient for the task.

### Experiment 2: Class-Weighted Partial Fine-Tuning

The second experiment adapted the pretrained model more extensively.

The final two Transformer layers were unfrozen:

- Layers 0–9: Frozen
- Layer 10: Trainable
- Layer 11: Trainable
- Classification head: Trainable

This resulted in approximately 5.33 million trainable parameters, representing 15.97% of the model's total parameters.

#### Class weighting

Class weights were calculated from the training-set distribution and incorporated into the CrossEntropyLoss function.

This increased the penalty for incorrect predictions on underrepresented categories.

The purpose was to reduce the model's tendency to favor the dominant Social Media category.

#### Training configuration

| Configuration | Value |
|---|---|
| Model | MiniLM-L12-H384 |
| Trainable Transformer layers | Final 2 layers |
| Frozen Transformer layers | First 10 layers |
| Loss function | Weighted CrossEntropyLoss |
| Optimizer | AdamW |
| Initial learning rate | 2e-5 |
| Batch size | 32 |
| Maximum epochs | 20 |
| Learning-rate scheduler | ReduceLROnPlateau |
| Checkpoint selection | Best validation Macro F1 |

The experiment ran for 20 epochs.

The best validation macro F1-score reached approximately **0.8403**.

## 13. Final Test Evaluation

The selected best-validation checkpoint was evaluated on the held-out test dataset.

The test dataset contained 2,519 emails.

### Overall test results

| Metric | Result |
|---|---:|
| Test loss | 0.4143 |
| Test accuracy | 91.23% |
| Test macro F1 | 0.8306 |
| Test weighted F1 | 0.91 |

### Per-category classification results

| Category | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Account & Security | 0.92 | 0.84 | 0.88 | 73 |
| Career & Job Opportunities | 0.88 | 0.91 | 0.89 | 46 |
| Education & Learning | 0.91 | 0.87 | 0.89 | 337 |
| Finance | 0.95 | 0.91 | 0.93 | 400 |
| News & Media | 0.73 | 0.79 | 0.76 | 91 |
| Others | 0.81 | 0.81 | 0.81 | 338 |
| Promotional & Marketing | 0.63 | 0.75 | 0.69 | 73 |
| Service & System Notifications | 0.54 | 0.79 | 0.64 | 53 |
| Social Media | 1.00 | 0.99 | 1.00 | 1,108 |

The model achieved a test macro F1-score of 0.8306, indicating that it learned useful classification patterns across the nine categories despite the imbalanced dataset.

Performance was strongest for Social Media and Finance.

Service & System Notifications and Promotional & Marketing remained more challenging categories.

## 14. Error Analysis and Observations

The validation and test confusion matrices were examined to understand the model's classification errors.

A major source of difficulty was overlapping email context.

For example, a financial institution can send different types of emails, including:

- Transaction notifications
- Promotional campaigns
- Security alerts
- Account updates
- General service notifications

These messages may originate from the same sender while belonging to different categories.

Sender information alone is therefore insufficient to distinguish the intended topic. The subject and body context must also be interpreted correctly.

Other observed errors involved:

- Promotional emails confused with financial notifications.
- Educational content confused with general informational emails.
- Service notifications confused with account and security messages.
- Emails with ambiguous or overlapping topics.

The annotation process is a likely contributor to some of these errors. Since the labels were generated through rule-assisted annotation and targeted review rather than complete manual verification, some incorrect or ambiguous labels may remain in the dataset.

These issues are documented as opportunities for future data-pipeline improvements.

No additional annotation correction or retraining was performed during the current evaluation phase.

## 15. Limitations

- The dataset originates from one Gmail account.
- The annotation process was rule-assisted.
- Not every email was individually human-reviewed.
- Some emails may be ambiguous or difficult to classify.
- Different email types from the same sender can have overlapping contexts.
- The dataset has an imbalanced category distribution.
- Text cleaning uses heuristic rules and may not detect every form of personal information.
- Results from this dataset may not generalize to all email users.

Email messages can contain personal and confidential information. Raw email content and identifiable records must not be published in a public repository.

## 16. Model Artifacts and Reproducibility

The selected model checkpoint and tokenizer artifacts are stored separately from the public source repository.

The model artifacts are retained in Google Drive to avoid unnecessarily publishing large model files or private data.

The public repository contains the model-development notebook and project documentation, not the original Gmail dataset or private preprocessing notebook.

## 17. Project Status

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
- Transformer model selection
- Tokenization and PyTorch data pipeline
- Frozen-backbone baseline experiment
- Class-weighted partial fine-tuning
- Validation and test evaluation
- Confusion matrix and error analysis

### Upcoming

- Model packaging and inference pipeline
- Model integration with the application backend
- Email classification and prioritization workflows
- Gmail integration
- Dashboard and email management functionality

## 18. Conclusion

The project has progressed from Gmail data extraction and preparation to the development and evaluation of a Transformer-based email classification model.

The selected MiniLM model, after class-weighted partial fine-tuning of its final two Transformer layers, achieved:

- **91.23% test accuracy**
- **0.8306 test macro F1-score**

The results demonstrate that the model can classify emails across the nine defined categories with useful performance.

However, annotation quality and overlapping email contexts remain important limitations.

The next stage will focus on packaging the selected checkpoint and integrating the classifier into the broader Smart Email Classifier application.
