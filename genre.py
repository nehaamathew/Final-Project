"""
Neha Mathew and Esther Wong
CSE 163, Section AE
Counts selected genre tags and plots how the percentages of
songs with those genres change over time for both general
song data and popular song data.
"""

import pandas as pd
import plotly.express as px


SELECT_GENRES = ["pop", "j-pop", "rock", "electropop", "edm",
                 "jazz", "metal",
                 "traditional japanese music style"]


def get_genre_data(songs):
    """
    Return a dictionary of selected genre tag counts in songs.
    """
    valid_data = songs["genre"].dropna()
    genre_count = {}

    for genre in SELECT_GENRES:
        genre_count[genre] = 0

    for genre_tags in valid_data:
        song_genres = genre_tags.split("|")
        song_genres = [item.lower() for item in song_genres]

        for genre in song_genres:
            if genre in genre_count:
                genre_count[genre] += 1
    return genre_count


def plot_genre_counts(songs):
    """
    Plots a bar chart of selected genre tag counts in songs.
    """
    genre_counts = get_genre_data(songs)
    counts = pd.Series(genre_counts).sort_values()
    fig = px.bar(
        x=counts.values,
        y=counts.index,
        orientation="h",
        title="Frequency of Selected Genre Tags",
        labels={
            "x": "Number of tag occurrences",
            "y": "Genre tag"
        }
    )

    fig.update_traces(textposition="outside")
    fig.write_image("genre_counts.png")
    fig.show()


def plot_genre_trends(songs, title, filename):
    """
    Plots the yearly percentage of tagged songs with each selected genre.
    Use title for the plot and save it to filename.
    """
    valid_data = songs.dropna(subset=["song_id", "year", "genre"])
    yearly_genre_share = {}

    for year, year_data in valid_data.groupby("year"):
        genre_counts = {genre: 0 for genre in SELECT_GENRES}
        total_tagged_songs = 0

        # Each song gets one vote per genre even if it has duplicate rows
        for _, song_rows in year_data.groupby("song_id"):
            song_genres = set()
            for genre_tags in song_rows["genre"]:
                for tag in genre_tags.split("|"):
                    tag = tag.strip().lower()
                    if tag:
                        song_genres.add(tag)

            if song_genres:
                total_tagged_songs += 1
                for genre in song_genres:
                    if genre in genre_counts:
                        genre_counts[genre] += 1

        if total_tagged_songs > 0:
            yearly_genre_share[year] = {
                genre: 100 * count / total_tagged_songs
                for genre, count in genre_counts.items()
            }

    years = sorted(yearly_genre_share)
    shares = []

    for genre in SELECT_GENRES:
        genre_shares = [yearly_genre_share[year][genre] for year in years]
        shares.append(genre_shares)

    fig = px.line(
        x=years,
        y=shares,
        title=title,
        markers=True
    )

    for trace, genre in zip(fig.data, SELECT_GENRES):
        trace.name = genre
        trace.hovertemplate = genre + ": %{y:.2f}%<extra></extra>"

    fig.update_layout(
        title=title,
        xaxis_title="Publication year",
        yaxis_title="Songs with genre tag (%)",
        legend_title="Genre",
        hovermode="x unified",
    )
    fig.update_xaxes(dtick=1)
    fig.write_image(filename, width=1100, height=550)
    fig.show()


def main():
    songs = pd.read_csv("songs.csv")
    popular_songs = songs.loc[songs["popular"] == 1]
    plot_genre_counts(songs)

    plot_genre_trends(
        songs,
        "Genre Share Among All Tagged Songs",
        "genre_trends.png",
    )

    plot_genre_trends(
        popular_songs,
        "Genre Share Among Popular Tagged Songs",
        "pop_genre_trends.png",
    )


if __name__ == "__main__":
    main()
