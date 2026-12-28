# Architecture Deep Dive

## 1. Network & Compute Layer
- **AWS Region**: `us-east-1` (configurable via parameters)
- **VPC CIDR**: `10.0.0.0/16`
- **Application Subnet**: Hosts the **AWS Lambda** orchestration & specialized AI router (VPC-attached with ENIs).
- **Private Data Subnet**: Hosts VPC endpoints for **Amazon DynamoDB** and secure access to **Amazon S3**.

## 2. AI & Search Services
| Service | Role | Key Features |
| :--- | :--- | :--- |
| **Amazon Lex V2** | Conversational AI | Intent recognition, NLU, slot filling, ASR, multi-turn state |
| **Amazon Comprehend** | NLP Safety & Governance | PII redaction, sentiment analysis, entity extraction |
| **Amazon Kendra** | Semantic Search Engine | ML-powered ranking, facet filtering, native document parsing |
| **Amazon Polly** | Voice Synthesis | Neural Text-to-Speech (MP3/PCM) |
| **Amazon Translate** | Localization (Optional) | Real-time multi-language query and response translation |

## 3. Ingestion & Document Pipeline
1. **Enterprise Sources**: Raw PDFs, FAQs, manuals, and wikis in **Amazon S3**, plus SaaS repositories via **Amazon Kendra Connectors** (SharePoint, Confluence, Salesforce).
2. **Indexing Pipeline**: Automated connector sync, document parsing, semantic indexing, and FAQ mapping managed natively by Kendra.
