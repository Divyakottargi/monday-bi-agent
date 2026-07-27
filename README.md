# Monday.com Business Intelligence Agent

## Project Overview

The **Monday.com Business Intelligence Agent** is an AI-powered analytics application that connects directly to Monday.com boards and transforms operational data into actionable business insights. It enables founders, managers, and leadership teams to ask natural language questions and receive AI-generated responses based on live project and sales data.

---

## Key Features

* Secure integration with the Monday.com GraphQL API
* Fetches data from Deals and Work Orders boards
* AI-powered conversational assistant using Google Gemini
* Interactive business dashboard with key performance indicators (KPIs)
* Leadership summary generation
* Cross-board business analysis
* Automatic data cleaning and normalization
* Handles missing and inconsistent values gracefully
* Interactive visualizations using Plotly

---

## Tech Stack

**Frontend**

* Streamlit

**Backend**

* Python

**AI**

* Google Gemini API

**Database / Data Source**

* Monday.com GraphQL API

**Libraries**

* Pandas
* Plotly
* Requests
* python-dotenv

---

## Project Structure

```text
project/
│
├── app.py
├── requirements.txt
├── .env
├── utils/
├── services/
├── dashboard/
└── README.md
```

---

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd monday-bi-agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file:

```env
MONDAY_API_KEY=YOUR_API_KEY
DEALS_BOARD_ID=YOUR_BOARD_ID
WORK_BOARD_ID=YOUR_BOARD_ID
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

### 4. Run the application

```bash
streamlit run app.py
```

---

## Application Workflow

1. User opens the Streamlit application.
2. Data is retrieved from Monday.com using the GraphQL API.
3. Data is cleaned and normalized.
4. KPIs and dashboards are generated.
5. User asks business questions in natural language.
6. Google Gemini analyzes the business data.
7. AI generates actionable insights and leadership summaries.

---

## Architecture

```text
                User
                  │
                  ▼
          Streamlit Frontend
                  │
                  ▼
        Business Logic (Python)
          │                 │
          ▼                 ▼
 Monday.com GraphQL API   Google Gemini
          │                 │
          ▼                 ▼
 Deals Board        AI Business Insights
 Work Orders Board
          │
          ▼
 Cleaned Business Data
          │
          ▼
 Dashboards + Reports + AI Responses
```

---

## Example Business Questions

* Which deals are most likely to close this month?
* What are the pending work orders?
* Which project has the highest priority?
* Show overall business performance.
* Generate a leadership summary.
* Identify potential business bottlenecks.

---

## Future Improvements

* SQL-based analytics
* Authentication and role-based access
* Voice-enabled AI assistant
* PDF and Excel report export
* Scheduled leadership email reports
* Historical trend analysis
* Predictive business analytics

---

## Author

**Divyashree Kottargi**

Computer Science Engineering Student
Full Stack Development Intern
