from flask import Flask, render_template, request
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib
matplotlib.use("Agg")  # Prevent Tkinter crash
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data/processed/cleaned_311.csv")
df["CreatedDate"] = pd.to_datetime(df["CreatedDate"])
df["combined_text"] = df["combined_text"].fillna("").astype(str)

# ---------------- VECTOR STORE ----------------
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(df["combined_text"])


# ---------------- SEARCH ----------------
def search(query, top_k=5):
    query_lower = query.lower()
    filtered_df = df

    if "noise" in query_lower:
        filtered_df = filtered_df[
            filtered_df["SRType"].str.contains("Noise", case=False, na=False)
        ]
    elif "water" in query_lower:
        filtered_df = filtered_df[
            filtered_df["SRType"].str.contains("Water", case=False, na=False)
        ]
    elif "sanitation" in query_lower:
        filtered_df = filtered_df[
            filtered_df["SRType"].str.contains("Sanitation", case=False, na=False)
        ]
    elif "animal" in query_lower:
        filtered_df = filtered_df[
            filtered_df["SRType"].str.contains("Animal", case=False, na=False)
        ]

    # Neighborhood detection
    for n in df["Neighborhood"].dropna().unique():
        if n.lower() in query_lower:
            filtered_df = filtered_df[
                filtered_df["Neighborhood"] == n
            ]
            break

    if filtered_df.empty:
        filtered_df = df

    query_vec = vectorizer.transform([query])
    tfidf_submatrix = vectorizer.transform(filtered_df["combined_text"])
    similarity = cosine_similarity(query_vec, tfidf_submatrix).flatten()
    top_indices = similarity.argsort()[-top_k:][::-1]

    return filtered_df.iloc[top_indices]


# ---------------- CONTEXT INSIGHTS ----------------
def generate_context_insights(query):
    if not query:
        return None

    query_lower = query.lower()

    # City-level resolution
    city_total = len(df)
    city_resolved = (df["Outcome"] == "Work completed").sum()
    city_resolution_rate = round(
        (city_resolved / city_total) * 100, 2
    ) if city_total > 0 else 0

    # Detect neighborhood
    neighborhood = None
    for n in df["Neighborhood"].dropna().unique():
        if n.lower() in query_lower:
            neighborhood = n
            break

    if not neighborhood:
        return {
            "city_resolution_rate": city_resolution_rate,
            "local_resolution_rate": None,
            "performance_status": None,
            "neighborhood": None
        }

    local_df = df[df["Neighborhood"] == neighborhood]
    local_total = len(local_df)
    local_resolved = (local_df["Outcome"] == "Work completed").sum()

    local_resolution_rate = round(
        (local_resolved / local_total) * 100, 2
    ) if local_total > 0 else 0

    performance_status = "healthy"
    if local_resolution_rate < city_resolution_rate:
        performance_status = "risk"

    return {
        "city_resolution_rate": city_resolution_rate,
        "local_resolution_rate": local_resolution_rate,
        "performance_status": performance_status,
        "neighborhood": neighborhood
    }


# ---------------- SUMMARY ----------------
def generate_summary(query, results_df, context=None):
    if results_df.empty:
        return "No matching records were found for this query."

    total = len(results_df)
    type_counts = results_df["SRType"].value_counts()
    top_type = type_counts.idxmax()
    top_type_pct = round((type_counts.max() / total) * 100, 2)

    summary = (
        f"Out of {total} matching service requests, "
        f"'{top_type}' accounts for {top_type_pct}% of complaints. "
    )

    if context and context.get("local_resolution_rate") is not None:
        local_rate = context["local_resolution_rate"]
        city_rate = context["city_resolution_rate"]
        neighborhood = context["neighborhood"]

        summary += (
            f"The local resolution rate in {neighborhood} is {local_rate}% "
            f"compared to the city-wide average of {city_rate}%. "
        )

        if local_rate > city_rate:
            summary += "The area is performing above the city average in service efficiency. "
        elif local_rate < city_rate:
            summary += "The area is performing below the city average, indicating potential service gaps. "
        else:
            summary += "The area aligns with the city-wide performance. "

    summary += "Continued monitoring can help identify recurring civic issues and improve operational response."

    return summary


# ---------------- ANALYTICS CARDS ----------------
def generate_analytics(results_df):
    if results_df.empty:
        return None

    total = len(results_df)
    resolved_count = (results_df["Outcome"] == "Work completed").sum()
    resolution_rate = round((resolved_count / total) * 100, 2)

    return {
        "total": total,
        "resolution_rate": resolution_rate,
        "common_agency": results_df["Agency"].mode()[0],
        "common_type": results_df["SRType"].mode()[0],
        "common_neighborhood": results_df["Neighborhood"].mode()[0]
    }


# ---------------- RESOLUTION CHART ----------------
def generate_resolution_chart(context):
    if not context or context["local_resolution_rate"] is None:
        return

    labels = ["City Resolution Rate", "Local Resolution Rate"]
    values = [
        context["city_resolution_rate"],
        context["local_resolution_rate"]
    ]

    plt.figure()
    plt.bar(labels, values)
    plt.ylabel("Resolution Rate (%)")
    plt.ylim(0, 100)
    plt.title("Local vs City Resolution Rate Comparison")

    os.makedirs("static", exist_ok=True)
    plt.tight_layout()
    plt.savefig("static/chart.png")
    plt.close()


# ---------------- TREND CHART ----------------
def generate_trend_chart():
    if df.empty:
        return

    monthly_counts = (
        df.set_index("CreatedDate")
        .resample("ME")
        .size()
    )

    plt.figure()
    monthly_counts.plot()
    plt.ylabel("Number of Complaints")
    plt.title("Monthly Complaint Trend")

    os.makedirs("static", exist_ok=True)
    plt.tight_layout()
    plt.savefig("static/trend.png")
    plt.close()


# ---------------- ROUTE ----------------
@app.route("/", methods=["GET", "POST"])
def index():

    results = []
    summary = ""
    analytics = None
    context = None

    if request.method == "POST":
        query = request.form["query"]

        results_df = search(query)
        analytics = generate_analytics(results_df)
        context = generate_context_insights(query)

        generate_resolution_chart(context)
        generate_trend_chart()

        results = results_df.to_dict(orient="records")
        summary = generate_summary(query, results_df, context)

    return render_template(
        "index.html",
        results=results,
        summary=summary,
        analytics=analytics,
        context=context
    )


if __name__ == "__main__":
    app.run(debug=True)
