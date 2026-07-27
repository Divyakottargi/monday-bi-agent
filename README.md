# Monday.com Business Intelligence Agent

## Overview

This project is an AI-powered Business Intelligence Assistant that connects to Monday.com boards and answers founder-level business questions.

## Features

- Dynamic Monday.com API Integration
- Reads Deals and Work Orders boards
- AI-powered conversational interface
- Business dashboard with KPIs
- Leadership Summary Generator
- Handles missing values
- Data cleaning and normalization
- Cross-board analysis

## Tech Stack

- Python
- Streamlit
- Monday.com GraphQL API
- Google Gemini API
- Pandas
- Plotly

## Setup

1. Clone the repository

2. Install dependencies

```
pip install -r requirements.txt
```

3. Create `.env`

```
MONDAY_API_KEY=xxxx
DEALS_BOARD_ID=xxxx
WORK_BOARD_ID=xxxx
GEMINI_API_KEY=xxxx
```

4. Run

```
streamlit run app.py
```

## Architecture

User

↓

Streamlit UI

↓

Gemini AI

↓

Monday API

↓

Deals + Work Orders

↓

Business Insights

## Future Improvements

- SQL Analytics
- Authentication
- Voice Assistant
- Export Reports
- Scheduled Leadership Emails