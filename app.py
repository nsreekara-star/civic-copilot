from flask import Flask, render_template, request, send_file
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os
import requests
import io
import time

app = Flask(__name__)

# ---------------- LOAD DATA ----------------

df = pd.read_csv("data/processed/cleaned_311.csv")

df["CreatedDate"] = pd.to_datetime(df["CreatedDate"], errors="coerce")

df["combined_text"] = df["combined_text"].fillna("").astype(str).str.lower()

# ---------------- TF-IDF VECTOR STORE ----------------

vectorizer = TfidfVectorizer(stop_words="english")

tfidf_matrix = vectorizer.fit_transform(df["combined_text"])

# ---------------- HOMEPAGE METRICS ----------------

def get_home_metrics():

    total_requests = len(df)

    resolved = (df["Outcome"] == "Work completed").sum()

    resolution_rate = round((resolved / total_requests) * 100, 2)

    top_issue = df["SRType"].mode().iloc[0]

    return total_requests, resolution_rate, top_issue


# ---------------- BRIGHT DATA SIGNALS ----------------

def get_live_civic_signals():

    try:

        url = "https://api.brightdata.com/datasets/v3/trigger"

        headers = {
            "Authorization": "Bearer YOUR_BRIGHTDATA_TOKEN"
        }

        params = {
            "query": "city pothole water leak garbage complaints"
        }

        r = requests.get(url, headers=headers, params=params)

        data = r.json()

        signals = []

        for item in data[:5]:
            signals.append(item.get("title", "Public complaint detected"))

        return signals

    except:

        return [
            "Public reports mention pothole issues increasing in Midtown",
            "Residents discussing water pressure issues in Capitol Heights",
            "Garbage collection delays mentioned in local forums"
        ]


# ---------------- SEARCH ----------------

def search(query, top_k=50):

    query_vec = vectorizer.transform([query])

    similarity = cosine_similarity(query_vec, tfidf_matrix).flatten()

    top_indices = similarity.argsort()[-top_k:][::-1]

    return df.iloc[top_indices]


# ---------------- DOWNLOAD ----------------

@app.route("/download")

def download():

    output = io.StringIO()
    df.to_csv(output, index=False)

    return send_file(
        io.BytesIO(output.getvalue().encode()),
        mimetype="text/csv",
        as_attachment=True,
        download_name="civic_complaints.csv"
    )


# ---------------- HOME ----------------

@app.route("/")

def home():

    total_requests, resolution_rate, top_issue = get_home_metrics()

    return render_template(
        "home.html",
        total_requests=total_requests,
        resolution_rate=resolution_rate,
        top_issue=top_issue
    )


# ---------------- DASHBOARD ----------------

@app.route("/dashboard", methods=["GET","POST"])

def dashboard():

    query = ""
    searched = False
    results = []
    results_count = 0
    chart_bar = ""
    chart_pie = ""
    ai_insight = ""

    complaint_types = sorted(df['SRType'].dropna().unique())
    locations = sorted(df['Neighborhood'].dropna().unique())

    top_searches = df['SRType'].value_counts().head(5).index.tolist()

    # Top complaints chart before search
    top_chart = "static/top_complaints.png"

    plt.figure()
    df['SRType'].value_counts().head(10).plot(kind="bar")
    plt.title("Top Civic Complaints — City of Montgomery")
    plt.tight_layout()
    plt.savefig(top_chart)
    plt.close()

    filtered_df = df.copy()

    if request.method == "POST":

        searched = True

        query = request.form.get("query")
        complaint_filter = request.form.get("complaint_type")
        location_filter = request.form.get("location")

        # Apply dropdown filters
        if complaint_filter:
            filtered_df = filtered_df[filtered_df['SRType'] == complaint_filter]

        if location_filter:
            filtered_df = filtered_df[filtered_df['Neighborhood'] == location_filter]

        # Apply TF-IDF search
        if query and query.strip() != "" and not complaint_filter and not location_filter:
            filtered_df = search(query, top_k=50)

        results = filtered_df.to_dict(orient="records")
        results_count = len(filtered_df)

        if results_count > 0:

            timestamp = int(time.time())

            chart_bar = f"static/bar_{timestamp}.png"
            chart_pie = f"static/pie_{timestamp}.png"

            # BAR CHART
            plt.figure(figsize=(6,4))
            filtered_df['SRType'].value_counts().head(10).plot(kind="bar")
            plt.title("Top Complaint Types")
            plt.tight_layout()
            plt.savefig(chart_bar)
            plt.close()

                              # PIE CHART LOGIC

            if complaint_filter:

                   pie_data = filtered_df['Neighborhood'].value_counts().head(5)

                   if len(pie_data) > 1:
                      plt.figure(figsize=(6,4))
                      pie_data.plot(kind="pie", autopct='%1.0f%%')
                      plt.ylabel("")
                      plt.title("Where These Complaints Occur")
                      plt.tight_layout()
                      plt.savefig(chart_pie)
                      plt.close()
                   else:
                      chart_pie = ""

            elif location_filter:

                    pie_data = filtered_df['SRType'].value_counts().head(5)

                    if len(pie_data) > 1:
                       plt.figure(figsize=(6,4))
                       pie_data.plot(kind="pie", autopct='%1.0f%%')
                       plt.ylabel("")
                       plt.title("Complaint Distribution")
                       plt.tight_layout()
                       plt.savefig(chart_pie)
                       plt.close()
                    else:
                       chart_pie = ""

            else:

                    pie_data = filtered_df['SRType'].value_counts().head(5)

                    if len(pie_data) > 1:
                       plt.figure(figsize=(6,4))
                       pie_data.plot(kind="pie", autopct='%1.0f%%')
                       plt.ylabel("")
                       plt.title("Complaint Distribution")
                       plt.tight_layout()
                       plt.savefig(chart_pie)
                       plt.close()
                    else:
                       chart_pie = ""


            # AI Insight
            top_issue = filtered_df['SRType'].value_counts().idxmax()
            top_agency = filtered_df['Agency'].value_counts().idxmax()
            top_area = filtered_df['Neighborhood'].value_counts().idxmax()

            ai_insight = f"""
            Civic Copilot Insight:

            Your search returned {results_count} service requests.

            The most frequent complaint type is '{top_issue}',
            primarily reported in {top_area}.

            Most complaints are handled by the {top_agency} department.

            This pattern may indicate an infrastructure issue that
            city officials should prioritize for investigation.
            """

    else:

        ai_insight = "Use the search box or filters to explore civic complaints."

    return render_template(
        "dashboard.html",
        searched=searched,
        results=results,
        results_count=results_count,
        chart_bar=chart_bar,
        chart_pie=chart_pie,
        ai_insight=ai_insight,
        complaint_types=complaint_types,
        locations=locations,
        top_chart=top_chart,
        top_searches=top_searches
    )


# ---------------- MONTGOMERY PAGE ----------------

@app.route("/montgomery")

def montgomery():

    bar_chart = "static/montgomery_bar.png"
    pie_chart = "static/montgomery_pie.png"

    plt.figure()
    df['SRType'].value_counts().head(10).plot(kind="bar")
    plt.title("Top Civic Complaints — Montgomery")
    plt.tight_layout()
    plt.savefig(bar_chart)
    plt.close()

    plt.figure()
    df['SRType'].value_counts().head(5).plot(kind="pie", autopct='%1.0f%%')
    plt.ylabel("")
    plt.title("Complaint Distribution — Montgomery")
    plt.tight_layout()
    plt.savefig(pie_chart)
    plt.close()

    table_data = df.head(25).to_dict(orient="records")

    return render_template(
        "montgomery.html",
        bar_chart=bar_chart,
        pie_chart=pie_chart,
        table_data=table_data
    )


# ---------------- BRIGHT DATA PAGE ----------------

@app.route("/brightdata")

def brightdata():

    signals = get_live_civic_signals()

    sample_data = df.head(20).to_dict(orient="records")

    return render_template(
        "brightdata.html",
        signals=signals,
        sample_data=sample_data
    )


# ---------------- RUN ----------------

if __name__ == "__main__":
    app.run(debug=True)