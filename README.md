# AI Lead Enquiry Classifier & Router

### Project 026 | Career Lab Consulting

## Business Problem
Classify incoming student enquiries and automatically route them to the correct sales / programme team.

## Features
- NLP Extraction: Programme, Location, Urgency, Intent
- LLM Classification (OpenAI + rule-based fallback)
- SQLite persistence with 5 tables
- Clean Streamlit Admin Dashboard
- Default Location: **Nagpur**

## Setup

```bash
pip install -r requirements.txt
python seed_data.py
streamlit run app.py
```

## Optional: OpenAI Key

```bash
copy .env.example .env
```

Edit `.env` and add your API key.

Without an API key, rule-based fallback automatically works.

## Project Structure

```text
ai_lead_classifier/
├── app.py
├── seed_data.py
├── requirements.txt
├── .env.example
├── database/
│   └── schema.sql
├── src/
│   ├── database.py
│   ├── nlp_processor.py
│   ├── llm_classifier.py
│   └── router.py
├── data/
├── prompts/
└── tests/
```

## Author

Saksham Mukesh Singh Thakur