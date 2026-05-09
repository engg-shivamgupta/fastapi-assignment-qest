from app.database.connection import MongoDBConnection
from app.models.schemas import *
from typing import Dict, Any, List
from pymongo.collection import Collection

class MongoDBTool:
    def __init__(self):
        self.db = MongoDBConnection.get_db()
    
    def _get_collection(self, collection_name: str) -> Collection:
        return self.db[collection_name]
    
    def find_documents(self, collection_name: str, query: Dict[str, Any]) -> List[Dict]:
        collection = self._get_collection(collection_name)
        return list(collection.find(query))
    
    def aggregate(self, collection_name: str, pipeline: List[Dict]) -> List[Dict]:
        collection = self._get_collection(collection_name)
        return list(collection.aggregate(pipeline))
    
    # Support Agent Specific Methods
    def find_client(self, **filters) -> List[Dict]:
        valid_filters = {k: v for k, v in filters.items() if v and k in ["name", "email", "phone"]}
        return self.find_documents("clients", valid_filters)
    
    def find_orders(self, order_id: str = None, client_id: str = None, status: str = None) -> List[Dict]:
        query = {}
        if order_id: query["_id"] = order_id
        if client_id: query["client_id"] = client_id
        if status: query["status"] = status
        return self.find_documents("orders", query)
    
    def get_payments(self, order_id: str) -> List[Dict]:
        return self.find_documents("payments", {"order_id": order_id})
    
    def get_courses(self, instructor: str = None, status: str = None) -> List[Dict]:
        query = {}
        if instructor: query["instructor"] = instructor
        if status: query["status"] = status
        return self.find_documents("courses", query)
    
    def get_classes(self, course_id: str = None, status: str = None) -> List[Dict]:
        query = {}
        if course_id: query["course_id"] = course_id
        if status: query["status"] = status
        return self.find_documents("classes", query)
    
    # Dashboard Agent Specific Methods
    def get_revenue_metrics(self) -> Dict[str, float]:
        pipeline = [
            {"$match": {"status": "paid"}},
            {"$group": {"_id": None, "total_revenue": {"$sum": "$amount"}}}
        ]
        result = self.aggregate("orders", pipeline)
        return result[0] if result else {"total_revenue": 0}
    
    def get_client_metrics(self) -> Dict[str, int]:
        pipeline = [
            {"$group": {
                "_id": "$status",
                "count": {"$sum": 1}
            }}
        ]
        results = self.aggregate("clients", pipeline)
        return {r["_id"]: r["count"] for r in results}
    
    def get_service_analytics(self) -> Dict[str, Any]:
        pipeline = [
            {"$lookup": {
                "from": "classes",
                "localField": "_id",
                "foreignField": "course_id",
                "as": "classes"
            }},
            {"$project": {
                "name": 1,
                "enrollment_count": {"$size": "$classes.attendees"}
            }},
            {"$sort": {"enrollment_count": -1}}
        ]
        return self.aggregate("courses", pipeline)
    
    def get_attendance_report(self, class_id: str) -> Dict[str, float]:
        pipeline = [
            {"$match": {"class_id": class_id}},
            {"$group": {
                "_id": "$class_id",
                "total": {"$sum": 1},
                "attended": {"$sum": {"$cond": ["$attended", 1, 0]}}
            }},
            {"$project": {
                "attendance_rate": {"$divide": ["$attended", "$total"]}
            }}
        ]
        result = self.aggregate("attendance", pipeline)
        return result[0] if result else {"attendance_rate": 0}