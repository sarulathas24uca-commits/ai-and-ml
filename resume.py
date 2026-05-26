from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# -----------------------------
# Job Description
# -----------------------------
job_description = """
python machine learning data science ai developer
deep learning model neural networks
"""

# -----------------------------
# Sample Resumes
# -----------------------------
resumes = [
    "python developer machine learning data science ai",
    "java backend developer spring boot microservices",
    "data analyst excel sql python visualization",
    "ai engineer deep learning neural networks tensorflow",
    "frontend developer html css javascript react",
    "civil engineer construction site management",
    "accountant finance gst tax auditing excel",
    "machine learning engineer python ai models"
]

# -----------------------------
# Combine job + resumes
# -----------------------------
documents = [job_description] + resumes

# -----------------------------
# Convert text to TF-IDF vectors
# -----------------------------
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(documents)

# -----------------------------
# Compute similarity
# -----------------------------
similarity_scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()

# -----------------------------
# Rank resumes
# -----------------------------
ranked_resumes = sorted(
    zip(resumes, similarity_scores),
    key=lambda x: x[1],
    reverse=True
)

# -----------------------------
# Display Results
# -----------------------------
print("\nAI Resume Screening Results\n")
print("Job Description Match Ranking:\n")

for i, (resume, score) in enumerate(ranked_resumes, 1):
    print(f"{i}. Score: {score:.2f}")
    print(f"Resume: {resume}")
    print("-" * 50)