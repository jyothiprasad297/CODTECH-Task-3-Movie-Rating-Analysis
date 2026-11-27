
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Sample movie rating dataset
data = {
    "Movie": [
        "Movie A", "Movie B", "Movie C", "Movie D",
        "Movie E", "Movie F", "Movie G", "Movie H",
        "Movie I", "Movie J", "Movie K", "Movie L"
    ],
    "Genre": [
        "Action", "Comedy", "Drama", "Action",
        "Romance", "Drama", "Comedy", "Thriller",
        "Romance", "Action", "Thriller", "Drama"
    ],
    "Rating": [8.5, 7.2, 9.0, 6.8, 8.1, 7.9,
               6.5, 8.7, 7.5, 9.2, 7.8, 8.4],
    "Votes": [1500, 900, 2000, 700, 1200, 1100,
              600, 1800, 850, 2500, 1000, 1600],
    "Year": [2020, 2021, 2019, 2022, 2020, 2018,
             2023, 2021, 2019, 2022, 2020, 2023]
}

df = pd.DataFrame(data)

print("MOVIE RATING ANALYSIS")
print("\nDataset:")
print(df)

print("\nStatistical Summary:")
print(df.describe())

print("\nAverage Rating:", round(df["Rating"].mean(), 2))
print("Highest Rating:", df["Rating"].max())
print("Lowest Rating:", df["Rating"].min())

print("\nTop Rated Movies:")
print(df.nlargest(5, "Rating")[["Movie", "Rating"]])

print("\nAverage Rating by Genre:")
print(df.groupby("Genre")["Rating"].mean())

# Graph 1: Rating distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Rating"], bins=6, kde=True)
plt.title("Movie Rating Distribution")
plt.savefig("rating_distribution.png")
plt.show()

# Graph 2: Average rating by genre
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Genre", y="Rating")
plt.title("Average Movie Rating by Genre")
plt.savefig("genre_ratings.png")
plt.show()

# Graph 3: Votes vs ratings
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Votes", y="Rating")
plt.title("Movie Votes vs Ratings")
plt.savefig("votes_vs_ratings.png")
plt.show()

# Graph 4: Ratings by year
plt.figure(figsize=(8, 5))
sns.lineplot(data=df, x="Year", y="Rating", marker="o")
plt.title("Movie Ratings by Year")
plt.savefig("ratings_by_year.png")
plt.show()

print("\nMOVIE RATING ANALYSIS COMPLETED!")
print("Note: This is a sample dataset, not official movie-rating data.")
