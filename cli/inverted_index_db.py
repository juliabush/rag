import json
import pickle


with open("./data/movies.json", "r") as file:
    data = json.load(file)
    movies = data["movies"]


class InvertedIndex:
    def __init__(self):
        self.index = {}
        self.docmap = {}

    def __add_document(self, doc_id, text):
        lowercase_text = text.lower()
        token_lines = text.splitlines()
        tokens = token_lines.split(" ")
        for token in tokens:
            self.index.add(token[doc_id])

    def get_documents(self, term):
        lower_case_term = term.lower()
        # do i need a for loop potencially here
        self.docmap.append(self.index[lower_case_term])
        return sorted(self.docmap)
    
    def build(self):
        for movie in movies:
            text = f"{movie['title']} {movie['descritpion']}"
            doc_id = self.get_documents(text)
            self.__add_document(self, doc_id, text)

    def save():
        pass
        # if cache directory doesnt exist, create
        # pickle.dunp(cache/index.pkl)
        # pickle.dump(cache/docmap.pkl)