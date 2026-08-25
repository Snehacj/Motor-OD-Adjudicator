class MappingStore:
    """
    Stores original identifier -> anonymized identifier mappings.

    For the prototype this is kept in memory.
    A production system should use secure persistent storage.
    """

    def __init__(self):
        self._mapping = {}

    def add_mapping(self, original: str, anonymized: str):
        self._mapping[anonymized] = original

    def get_original(self, anonymized: str):
        return self._mapping.get(anonymized)

    def get_all(self):
        return self._mapping.copy()

    def clear(self):
        self._mapping.clear()