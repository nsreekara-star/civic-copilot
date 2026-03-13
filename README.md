# Civic Copilot

### AI-Assisted Civic Complaint Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Framework](https://img.shields.io/badge/Framework-Flask-green)
![Status](https://img.shields.io/badge/Project-Demo-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

## Overview

**Civic Copilot** is an AI-assisted platform designed to explore and analyze civic complaint datasets. The system helps transform large civic datasets into meaningful insights using search, filtering, and visual analytics.

Cities often receive thousands of complaints related to infrastructure issues such as potholes, water leaks, garbage collection delays, and streetlight failures. These datasets are typically large and difficult to interpret quickly.

Civic Copilot simplifies this process by allowing users to search complaints, explore categories, and visualize patterns through analytics dashboards.

---

## Demo Video

Project demonstration:

https://drive.google.com/file/d/1vhls-0CZ3_bQ1hCgm4gtNIEDXxOHE0ps/view

The demo walks through:

* Homepage overview
* Civic complaint dashboard
* Top complaint category exploration
* AI-generated insights
* Visual analytics
* Montgomery dataset analysis
* External civic signal exploration

---

## Key Features

### Civic Complaint Search

Users can search and explore civic complaints using a simple interface.

### Complaint Category Insights

The platform identifies the most frequent complaint categories within the dataset.

### AI Insight Generation

The system analyzes filtered results and generates short summaries highlighting patterns in civic complaints.

### Visual Analytics

Charts and graphs display complaint distributions and trends.

### Dataset Exploration

The project demonstrates structured civic data analysis using the Montgomery civic complaint dataset.

### External Civic Signals

The platform demonstrates how external civic signals could complement official datasets.

---

## System Architecture

Basic workflow:

User Query
↓
Flask Web Application
↓
Data Processing (Pandas)
↓
Similarity Search (TF-IDF + Cosine Similarity)
↓
AI Insight Generation
↓
Visual Analytics

---

## Project Structure

civic-copilot

app.py

data
    dataset.csv

templates
    index.html
    dashboard.html
    montgomery.html
    brightdata.html

static
    css
    js
    images

README.md

---

## Technologies Used

Python
Flask
HTML / CSS
JavaScript
Pandas
Scikit-learn
Matplotlib

The system uses **TF-IDF vectorization** and **cosine similarity** to enable intelligent complaint search and analysis.

---

## Running the Project Locally

### 1 Install dependencies

pip install flask pandas scikit-learn matplotlib requests beautifulsoup4

### 2 Run the application

python app.py

### 3 Live Demo

The project is deployed and accessible online:

https://sreekara.pythonanywhere.com


---

## Deployment

The project is deployed using the Python hosting platform **PythonAnywhere**.

Deployment steps:

1 Upload project files to PythonAnywhere
2 Configure a Flask web application
3 Update the WSGI configuration to point to `app.py`
4 Install required dependencies
5 Reload the web app

---

## Dataset

The project demonstrates civic complaint analysis using a dataset inspired by Montgomery County civic complaints.

Example dataset fields include:

* Complaint category
* Location
* Responsible department
* Description
* Status

---

## Hackathon Submission Overview

### Problem

Modern cities receive thousands of civic complaints related to infrastructure issues such as potholes, water leaks, garbage collection delays, and streetlight failures.

Although these datasets are publicly available, they are often large and difficult to analyze quickly.

---

### Solution

**Civic Copilot** provides a simple AI-assisted platform that helps users explore civic complaint datasets using search and visual analytics.

The platform allows users to:

* search complaints
* explore top complaint categories
* view charts and analytics
* generate automated insight summaries

---

### Impact

Platforms like Civic Copilot can help:

* improve transparency in civic infrastructure reporting
* help administrators identify recurring problems
* support research using civic datasets
* encourage data-driven decision making

---

## Author

**S. Sreekara Narayana**
Electrical and Electronics Engineering
MVSR Engineering College
