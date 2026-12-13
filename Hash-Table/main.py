class HashTable:
    def __init__(self):
        self.collection = {}

    def hash(self, string):
        return sum(ord(char) for char in string)

    def add(self, key, value):
        hashed = self.hash(key)

        if hashed not in self.collection:
            self.collection[hashed] = {}

        self.collection[hashed][key] = value

    def remove(self, key):
        hashed = self.hash(key)

        if hashed in self.collection and key in self.collection[hashed]:
            del self.collection[hashed][key]

            # Remove the hash bucket if it becomes empty
            if not self.collection[hashed]:
                del self.collection[hashed]

    def lookup(self, key):
        hashed = self.hash(key)

        if hashed in self.collection and key in self.collection[hashed]:
            return self.collection[hashed][key]

        return None