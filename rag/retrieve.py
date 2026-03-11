import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load cleaned data
df = pd.read_csv("data/processed/cleaned_311.csv")
df = pd.read_csv("data/processed/cleaned_311.csv")

df["combined_text"] = df["combined_text"].fillna("").astype(str)



# Initialize vectorizer
vectorizer = TfidfVectorizer(stop_words="english")

# Fit and transform text
tfidf_matrix = vectorizer.fit_transform(df["combined_text"])

def search(query, top_k=5):
    query_vec = vectorizer.transform([query])
    similarity = cosine_similarity(query_vec, tfidf_matrix).flatten()
    top_indices = similarity.argsort()[-top_k:][::-1]
    
    results = df.iloc[top_indices][["ServiceRequestNum", "SRType", "Neighborhood", "Outcome"]]
    return results

# Test search
if __name__ == "__main__":
    user_query = input("Enter your query: ")
    results = search(user_query)
    print("\nTop Matching Requests:\n")
    print(results)
