# Civic Copilot

AI-powered civic insights platform built for the **Worldwide Vibes Hackathon 2026**.

Civic Copilot analyzes city 311 service request data and allows users to ask questions in natural language to understand civic issues, resolution efficiency, and community trends.

Instead of manually exploring large datasets, users can simply type questions like:

* "Noise complaints in South Baltimore"
* "Water issues in downtown"
* "Sanitation problems in my neighborhood"

The system retrieves relevant civic records, summarizes the findings, and visualizes patterns through charts.

---

## Problem

Cities generate thousands of service requests through 311 systems.
However, this information is difficult for residents to explore and understand.

Citizens often cannot easily answer questions like:

* What are the most common complaints in my area?
* Is my neighborhood being serviced efficiently?
* Are issues improving over time?

Civic Copilot helps bridge that gap.

---

## Solution

Civic Copilot combines **data retrieval, AI summarization, and civic analytics** to make public service data accessible.

The system:

1. Retrieves relevant 311 service requests using **semantic search**
2. Generates **AI-powered summaries**
3. Visualizes patterns through **interactive charts**

This enables residents, journalists, and policymakers to quickly understand local civic conditions.

---

## Key Features

### AI Civic Search

Users ask questions in natural language and the system retrieves the most relevant civic records.

### Automated Civic Summary

The system generates a clear explanation of patterns found in the data.

### Resolution Rate Comparison

Compares local neighborhood performance against city-wide averages.

### Civic Data Visualization

Three analytics charts help users understand trends:

* Resolution rate comparison
* Top complaint categories
* Monthly complaint trends

---

## Technology Stack

* **Python**
* **Flask**
* **Pandas**
* **Scikit-learn (TF-IDF semantic search)**
* **Matplotlib (analytics charts)**
* **Open Data (311 Service Requests Dataset)**

---

## Project Structure

```
civic_copilot
│
├── app.py
├── requirements.txt
├── README.md
│
├── data
│   ├── raw
│   └── processed
│
├── templates
│   └── index.html
│
├── static
│   └── charts
│
└── venv
```

---

## How to Run the Project

Clone the repository:

```
git clone https://github.com/nsreekara-star/civic-copilot.git
cd civic-copilot
```

Create a virtual environment:

```
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

Run the application:

```
python app.py
```

Then open the browser:

```
http://127.0.0.1:5000
```

---

## Example Queries

* Noise complaints in South Baltimore
* Water issues near downtown
* Sanitation complaints in Baltimore
* Animal control requests

---

## Hackathon

Project created for:

**Worldwide Vibes Hackathon 2026**

Category:
**Civic Access & Community Communication**

---

## Author

S. Sreekara Narayana
EEE 2nd Year
MVSR Engineering College
GitHub: https://github.com/nsreekara-star

---

## Future Improvements

* Live city data scraping
* Real-time civic alerts
* AI-powered sentiment tracking from public discussions
* Integration with official city dashboards

---

## License

Open-source project for learning and civic innovation.

## Team

**Team Name:** Synapse Labs
**Participant:** S. Sreekara Narayana
**Role:** Developer / AI Engineer

MVSR Engineering College – EEE 2nd Year
