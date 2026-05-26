from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

# Sample user-item ratings matrix
data = {
    'Movie_A': [5, 4, 0, 1],
    'Movie_B': [4, 0, 0, 1],
    'Movie_C': [1, 1, 0, 5],
    'Movie_D': [0, 0, 5, 4],
    'Movie_E': [0, 1, 5, 4]
}

# Users
users = ['User1', 'User2', 'User3', 'User4']

# Create DataFrame
ratings = pd.DataFrame(data, index=users)

print("Ratings Matrix:")
print(ratings)

# Compute similarity between users
similarity = cosine_similarity(ratings)

# Convert similarity matrix to DataFrame
similarity_df = pd.DataFrame(similarity, index=users, columns=users)

print("\nUser Similarity Matrix:")
print(similarity_df)

# Recommendation function
def recommend_movies(user_name, top_n=2):
    similar_users = similarity_df[user_name].sort_values(ascending=False)

    # Ignore self similarity
    similar_users = similar_users.drop(user_name)

    recommended_movies = {}

    for sim_user in similar_users.index:
        sim_score = similar_users[sim_user]

        for movie in ratings.columns:
            # Recommend only unrated movies
            if ratings.loc[user_name, movie] == 0:
                recommended_movies[movie] = recommended_movies.get(movie, 0) + (
                    ratings.loc[sim_user, movie] * sim_score
                )

    # Sort recommendations
    sorted_movies = sorted(recommended_movies.items(), key=lambda x: x[1], reverse=True)

    return sorted_movies[:top_n]

# Test recommendation
user = "User1"
recommendations = recommend_movies(user)

print(f"\nRecommended movies for {user}:")
for movie, score in recommendations:
    print(f"{movie} (score: {score:.2f})")