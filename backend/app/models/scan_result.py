import uuid
from datetime import datetime

scan_store = {}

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
        return self.__dict__

    def save(self):
        scan_store[self.id] = self
        return self

    @staticmethod
    def get(scan_id):
        return scan_store.get(scan_id)

    @staticmethod
    def all_scans():
        return list(reversed(list(scan_store.values())))