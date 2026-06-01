import uuid
from datetime import datetime
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db     = client["scanstrike"]
scans  = db["scans"]

class ScanResult:
    def __init__(self, target: str, scan_type: str):
        self.id               = str(uuid.uuid4())[:8]
        self.target           = target
        self.scan_type        = scan_type
        self.status           = "pending"
        self.message          = ""
        self.timestamp        = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.open_ports       = []
        self.vulnerabilities  = []
        self.critical_count   = 0
        self.high_count       = 0
        self.medium_count     = 0
        self.low_count        = 0
        self.info_count       = 0
        self.highest_severity = "N/A"

    def to_dict(self):
        data = self.__dict__.copy()
        data.pop('_id', None)
        return data

    def save(self):
        scans.insert_one(self.__dict__.copy())
        return self

    def update(self):
        scans.update_one(
            {"id": self.id},
            {"$set": self.__dict__.copy()}
        )

    @staticmethod
    def get(scan_id):
        doc = scans.find_one({"id": scan_id}, {"_id": 0})
        if not doc:
            return None
        obj = ScanResult.__new__(ScanResult)
        obj.__dict__.update(doc)
        return obj

    @staticmethod
    def all_scans():
        docs = list(scans.find({}, {"_id": 0}).sort("timestamp", -1))
        results = []
        for doc in docs:
            obj = ScanResult.__new__(ScanResult)
            obj.__dict__.update(doc)
            results.append(obj)
        return results