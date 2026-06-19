movie_data = {
    "Interstellar": ["sci-fi", "space", "adventure"],
    "Inception": ["sci-fi", "thriller", "action"],
    "The Matrix": ["sci-fi", "action"],
    "John Wick": ["action", "thriller"],
    "Mission Impossible": ["action", "spy"],
    "Mad Max: Fury Road": ["action", "adventure"],
    "The Mask": ["comedy"],
    "Rush Hour": ["comedy", "action"],
    "Free Guy": ["comedy", "action"],
    "Forrest Gump": ["drama", "romance"],
    "The Shawshank Redemption": ["drama"],
    "The Pursuit of Happyness": ["drama", "inspirational"]
}

user_input = input(
    "Enter interests separated by commas: "
).lower()

user_tags = [
    tag.strip()
    for tag in user_input.split(",")
]

recommendations = []

for movie, tags in movie_data.items():

    score = len(
        set(user_tags).intersection(tags)
    )

    if score > 0:

        recommendations.append(
            (movie, score)
        )

recommendations.sort(
    key=lambda x: x[1],
    reverse=True
)

if recommendations:

    print("\nRecommended Movies:\n")

    for movie, score in recommendations:

        print(
            f"{movie} (Match Score: {score})"
        )

    with open(
        "outputs/results.txt",
        "w"
    ) as file:

        file.write(
            f"User Interests: {user_input}\n\n"
        )

        for movie, score in recommendations:

            file.write(
                f"{movie} - Score {score}\n"
            )

else:

    print(
        "\nNo recommendations found."
    )