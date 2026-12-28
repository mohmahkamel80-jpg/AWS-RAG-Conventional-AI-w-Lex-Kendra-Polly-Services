# Security, Governance & Observability

## Well-Architected Alignment (Security Pillar)
- **Identity & Access Management (IAM)**: Least-privilege execution role for Lambda granting only `kendra:Query`, `comprehend:DetectPiiEntities`, `comprehend:DetectSentiment`, `polly:SynthesizeSpeech`, `translate:TranslateText`, and scoped DynamoDB read/write permissions.
- **Data Protection**:
  - **PII Redaction**: All user inputs pass through Amazon Comprehend before querying Kendra or persisting to DynamoDB.
  - **Secrets Manager**: Stores third-party connector credentials and API keys.
  - **Encryption at Rest**: SSE-S3/KMS for S3 document/audio buckets and AWS-managed KMS keys for DynamoDB and Kendra.
- **Observability**:
  - **Amazon CloudWatch**: Structured JSON logs for Lambda, Lex intent metrics, and custom alarms.
  - **AWS X-Ray**: Active tracing enabled across Lambda, Kendra, and Comprehend calls.
