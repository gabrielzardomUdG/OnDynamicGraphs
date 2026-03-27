from arango import ArangoClient
from app.errors.AppControlledError import AppControlledError
from app.utils.LoggerMixin import LoggerMixin


class ArangoDBConnector(LoggerMixin):
    def __init__(self, url: str, database: str, username: str, password: str):
        self.database: str = database
        self.username: str = username
        self.password: str = password
        self._client: ArangoClient = ArangoClient(hosts=url)
        self._sys_db =  self._client.db("_system", username=self.username, password=self.password)
        self._db =      self._client.db(self.database, username=self.username, password=self.password)

    def create_database(self) -> bool:

        if not self._sys_db.has_database(self.database):
            self._sys_db.create_database(self.database)
            self._db = self._client.db(self.database, username=self.username, password=self.password)
            self.log(f"DB : {self.database} created")
            return True

        self.log(f"DB : {self.database} already exists")
        return False

    def drop_database(self) -> bool:

        if self._sys_db.has_database(self.database):
            self._sys_db.delete_database(self.database)
            self._db = None
            self.log(f"DB : {self.database} dropped")
            return True

        self.log(f"Drop for DB : {self.database}, not required, DB does not exists.")
        return False

    def create_collection(self, collection_name: str, edge: bool = False) -> bool:

        if not self._db.has_collection(collection_name):
            self._db.create_collection(collection_name, edge=edge)
            self.log(f"Collection : {collection_name} created")
            return True

        self.log(f"Collection : {collection_name} already exists")
        return False

    def drop_collection(self, collection_name: str) -> bool:

        if self._db.has_collection(collection_name):
            self._db.delete_collection(collection_name)
            self.log(f"Collection : {collection_name} dropped")
            return True

        self.log(f"Drop for DB : {collection_name}, not required, DB does not exists.")
        return False

    def insert_document(self, collection_name: str, document: dict | list[dict], overwrite: bool = False) -> dict | list:

        if not self._db.has_collection(collection_name):
            raise AppControlledError(f"Collection : {collection_name} does not exist")

        collection = self._db.collection(collection_name)

        if isinstance(document, list):
            result = collection.insert_many(document, overwrite=overwrite, return_new=True)
            self.log(f"Inserted {len(result)} documents into {collection_name}")
        else:
            result = collection.insert(document, overwrite=overwrite, return_new=True)
            self.log(f"Document inserted into {collection_name} with _key: {result['_key']}")

        return result
