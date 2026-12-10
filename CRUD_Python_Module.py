
# Example Python Code to Insert a Document

from pymongo import MongoClient
from bson.objectid import ObjectId
from pymongo.errors import PyMongoError
from getpass import getpass

class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username='aacuser', password=None):
        # Initializing the MongoClient. This helps to access the MongoDB
        # databases and collections. This is hard-wired to use the aac
        # database, the animals collection, and the aac user.
        #
        # You must enter your password for your environment.
        #
        # Connection Variables
        #
        USER = username
        PASS = password if password is not None else getpass("Enter MongoDB password: ")
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'
        #
        # Initialize Connection
        #
        self.client = MongoClient(
            host=HOST,
            port=PORT,
            username=USER,
            password=PASS,
            authSource='admin',
            serverSelectionTimeoutMS=5000
        )

        self.database = self.client['%s' % (DB)]
        self.collection = self.database['%s' % (COL)]

    # Create a method to return the next available record number for use in the create method

    # Complete this create method to implement the C in CRUD.
    def create(self, data):
        if isinstance(data, dict) and data:
            try:
                result = self.database.animals.insert_one(data)
                return result.acknowledged
            except (PyMongoError, TypeError, ValueError) as error:
                print("Error inserting document:", error)
                return False
        else:
            return False

    # Create method to implement the R in CRUD.
    def read(self, query):
        if isinstance(query, dict):
            try:
                cursor = self.database.animals.find(query)
                return list(cursor)
            except (PyMongoError, TypeError, ValueError) as error:
                print("Error reading documents:", error)
                return []
        else:
            return []

    # Update method to implement the U in CRUD.
    def update(self, query, new_values):
        if isinstance(query, dict) and query and isinstance(new_values, dict) and new_values:
            try:
                result = self.database.animals.update_many(
                    query, {"$set": new_values}
                )
                return result.modified_count
            except (PyMongoError, TypeError, ValueError) as error:
                print("Error updating documents:", error)
                return 0
        else:
            return 0

    # Delete method to implement the D in CRUD.
    def delete(self, query):
        if isinstance(query, dict) and query:
            try:
                result = self.database.animals.delete_many(query)
                return result.deleted_count
            except (PyMongoError, TypeError, ValueError) as error:
                print("Error deleting documents:", error)
                return 0
        else:
            return 0
