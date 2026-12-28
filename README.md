# Conversational AI RAG with Amazon Lex, Kendra, Comprehend, Polly & Translate

A production-ready, multi-channel **Conversational AI Retrieval-Augmented Generation (RAG)** architecture built on AWS managed AI services—requiring **zero manual vector embeddings**.

![Architecture Diagram](assets/architecture-diagram.jpg)

---

## 📋 Overview

This repository provides complete solution architecture documentation, AWS Well-Architected alignment, deployment templates, and orchestration code for **Option 3: Conversational AI RAG with Amazon Lex, Amazon Kendra & Specialized AI Services**.

### Key Features & Capabilities
- **Multi-Channel Voice & Chat Interface**: Powered by **Amazon Lex V2** (ASR/NLU, intent recognition, slot filling, and multi-turn state) across Web Chat, Mobile, Voice UI, and Amazon Connect.
- **NLP-Driven Semantic Search (No Manual Embeddings)**: **Amazon Kendra** provides enterprise semantic indexing over Amazon S3 documents (PDFs, FAQs, manuals, wikis) and SaaS connectors (SharePoint, Confluence, Salesforce).
- **Automated PII & Compliance Checks**: **Amazon Comprehend** inspects incoming queries and outgoing responses for PII redaction, sentiment analysis, entity extraction, and safety filtering.
- **Multilingual & Voice Synthesis**: Optional **Amazon Translate** for multi-language query/response translation, and **Amazon Polly** (Neural TTS) to synthesize voice responses (MP3/PCM).
- **Context Caching & Auditing**: **Amazon DynamoDB** stores conversation history, session state, user context, and search cache, with DynamoDB Streams enabled for analytics and auditing.

---

## 🏗️ Request Flow

1. **User Interaction**: User speaks or types a query into the Amazon Lex chatbot interface (Web, Mobile, Voice UI, or Amazon Connect).
2. **Intent & Fulfillment**: Lex recognizes intent, extracts slots, and triggers the **AWS Lambda** fulfillment webhook.
3. **Safety & PII Inspection**: Lambda calls **Amazon Comprehend** to inspect the query for PII, sentiment, and safety policies.
4. **Semantic Retrieval**: Lambda queries **Amazon Kendra** using the sanitized user query for semantic document retrieval.
5. **Ranked Context**: Kendra returns ranked text passages, FAQ matches, and source document snippets.
6. **Context & History Assembly**: Lambda constructs the prompt/response by combining retrieved knowledge with conversation history from **Amazon DynamoDB**.
7. **Voice & Translation Synthesis**: For multilingual users, **Amazon Translate** handles translation. For voice users, **Amazon Polly** synthesizes the text response into neural speech.
8. **Response & State Update**: Lex returns the text/audio response to the user and updates the DynamoDB session state.

---

## 📂 Repository Structure

```text
aws-conversational-ai-rag/
├── assets/
│   └── architecture-diagram.jpg      # High-resolution AWS architecture diagram
├── docs/
│   ├── architecture-deep-dive.md     # Detailed component specs & VPC/network design
│   ├── security-and-governance.md    # IAM, Secrets Manager, PII redaction & Well-Architected alignment
│   └── diagrams/
│       └── flow.mmd                  # Editable Mermaid sequence & architecture diagram
├── infrastructure/
│   └── template.yaml                 # AWS SAM / CloudFormation starter template
├── src/
│   └── lambda/
│       ├── handler.py                # Lambda fulfillment & AI orchestration router
│       └── requirements.txt          # Python dependencies (boto3)
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🚀 Quick Start & Deployment

### Prerequisites
- AWS CLI v2 configured with appropriate IAM permissions
- AWS SAM CLI
- Python 3.12+
- An active **Amazon Kendra** index (Developer or Enterprise Edition)

### Deploy the Orchestration Stack
```bash
cd infrastructure
sam build
sam deploy --guided
```

---

## 🔒 Security & Observability
- **Network Isolation**: Core orchestration runs inside private VPC subnets (`10.0.0.0/16`) with dedicated security groups.
- **Secrets Management**: API keys and connector credentials are stored and rotated in **AWS Secrets Manager**.
- **Monitoring & Tracing**:
  - **Amazon CloudWatch**: Conversational metrics, Lex intent tracking, and Lambda invocation logs.
  - **AWS X-Ray**: End-to-end distributed tracing across Lex, Lambda, Kendra, and Comprehend.
- **Archival**: Call logs and recorded audio transcripts are archived in **Amazon S3**.

---

## 📝 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
