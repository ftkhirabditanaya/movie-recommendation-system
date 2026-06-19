# Movie Recommendation System

## Overview

This project implements a simple content-based movie recommendation system using Python. The system recommends movies based on user interests by matching movie tags and calculating similarity scores.

## Features

- Accepts user interests as input
- Supports multiple interests
- Uses tag-based content filtering
- Calculates similarity scores
- Ranks recommendations based on relevance
- Stores recommendations in a text file

## Technologies Used

- Python 3
- File Handling
- Lists
- Dictionaries
- Set Operations

## Project Structure

Movie_Recommendation_System/

├── recommendation.py
├── requirements.txt
├── README.md
├── outputs/
│   └── results.txt

## How It Works

1. User enters one or more interests.
2. The system compares user interests with movie tags.
3. A similarity score is calculated for each movie.
4. Movies are ranked according to their scores.
5. Recommendations are displayed and saved.

## Example Input

action, thriller

## Example Output

Inception (Match Score: 2)

John Wick (Match Score: 2)

The Matrix (Match Score: 1)

Mission Impossible (Match Score: 1)

Mad Max: Fury Road (Match Score: 1)

Rush Hour (Match Score: 1)

Free Guy (Match Score: 1)

## Learning Outcomes

- Logic Building
- Pattern Matching
- Recommendation Concepts
- User Input Handling
- File Operations
- Basic Similarity Scoring

## Future Improvements

- Larger movie dataset
- Cosine similarity implementation
- User rating system
- GUI using Streamlit
- Collaborative filtering techniques