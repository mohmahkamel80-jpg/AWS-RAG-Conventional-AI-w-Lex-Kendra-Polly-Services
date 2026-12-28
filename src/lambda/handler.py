import json
import os
import boto3
from datetime import datetime, timezone

kendra = boto3.client("kendra")
comprehend = boto3.client("comprehend")
polly = boto3.client("polly")
dynamodb = boto3.resource("dynamodb")

KENDRA_INDEX_ID = os.environ.get("KENDRA_INDEX_ID", "")
TABLE_NAME = os.environ.get("SESSION_TABLE_NAME", "ConversationalRAGSessions")
table = dynamodb.Table(TABLE_NAME)


def redact_pii(text: str) -> str:
    response = comprehend.detect_pii_entities(Text=text, LanguageCode="en")
    entities = sorted(response.get("Entities", []), key=lambda x: x["BeginOffset"], reverse=True)
    redacted = text
    for ent in entities:
        redacted = redacted[: ent["BeginOffset"]] + f"[{ent['Type']}]" + redacted[ent["EndOffset"] :]
    return redacted


def query_kendra(query_text: str) -> str:
    if not KENDRA_INDEX_ID:
        return "Kendra Index ID is not configured."
    res = kendra.query(IndexId=KENDRA_INDEX_ID, QueryText=query_text)
    results = res.get("ResultItems", [])
    if not results:
        return "I could not find a relevant answer in the knowledge base."
    top_excerpt = results[0].get("DocumentExcerpt", {}).get("Text", "")
    return top_excerpt or "I found a document, but no text excerpt was returned."


def lambda_handler(event, context):
    session_id = event.get("sessionId", "default-session")
    user_query = event.get("inputTranscript", "")

    sanitized_query = redact_pii(user_query) if user_query else ""
    answer = query_kendra(sanitized_query) if sanitized_query else "Please ask a question."

    table.put_item(
        Item={
            "session_id": session_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "query": sanitized_query,
            "answer": answer,
        }
    )

    return {
        "sessionState": {
            "dialogAction": {"type": "Close"},
            "intent": {"name": event.get("sessionState", {}).get("intent", {}).get("name", "RAGIntent"), "state": "Fulfilled"},
        },
        "messages": [{"contentType": "PlainText", "content": answer}],
    }
