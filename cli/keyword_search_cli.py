#!/usr/bin/env python3

import argparse
import json
import string
from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    with open("./data/movies.json", "r") as file:
        data = json.load(file)
        movies = data["movies"]

    with open("./data/stopwords.txt", "r") as file:
        word_list = file.read().splitlines()

    results = []
    for movie in movies:
        lower_case_title = movie["title"].lower()
        table = str.maketrans("", "", string.punctuation)
        cleaned_movie = lower_case_title.translate(table)
        split_query = args.query.split(" ")
        filtered_query = [word for word in split_query if word not in word_list]
        for query in filtered_query:
            stemmed_query = stemmer.stem(str(query))
            if stemmed_query in cleaned_movie:
                results.append(movie)

    match args.command:
        case "search":
            print(f"Searching for: {args.query}")
            count = 1
            for result in results:
                print(f"{count}. {result}")
                count = count + 1
            pass
        case _:
            parser.print_help()

if __name__ == "__main__":
    main()