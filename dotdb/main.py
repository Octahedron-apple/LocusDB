import numpy as np
import pickle
import os

class DataBase:
    def __init__(self, Dimensions, Path):
        self.dimensions = Dimensions
        self.path = Path
        self.DB = []
    def insert(self, point):
        if point.dimensions != self.dimensions:
            raise ValueError("Point dimensions do not match database dimensions")
        self.DB.append(point)
    def save(self):
        with open(self.path, 'wb') as f:
            pickle.dump(self.DB, f)
    def load(self):
        with open(self.path, 'rb') as f:
            self.DB = pickle.load(f)
    def delete(self, text=None):
        if text is None:
            self.DB = []
            if os.path.exists(self.path):
                os.remove(self.path)
        else:
            self.DB = [p for p in self.DB if p.text != text]
    def search(self, point, k):
        query_vector = np.array(point.embedding)
        query_norm = np.linalg.norm(query_vector)
        results = []
        for db_point in self.DB:
            db_vector = np.array(db_point.embedding)
            db_norm = np.linalg.norm(db_vector)
            if query_norm == 0 or db_norm == 0:
                similarity = 0.0
            else:
                similarity = np.dot(query_vector, db_vector) / (query_norm * db_norm)    
            results.append((similarity, db_point))
        def get_similarity(item):
            return item[0]     
        results.sort(key=get_similarity, reverse=True)
        return results[:k]

class point:
    def __init__(self, text, dimensions, embedding):
        self.text=text
        self.dimensions=dimensions
        self.embedding=embedding


