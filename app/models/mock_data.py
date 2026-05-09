from app.database.connection import MongoDBConnection
from datetime import datetime, timedelta
import random
import string

def generate_mock_data():
    db = MongoDBConnection.get_db()
    
    # Clean existing collections
    for collection in ["clients", "orders", "payments", "courses", "classes", "attendance"]:
        db[collection].delete_many({})
    
    # Generate clients
    clients = []
    for i in range(1, 51):
        clients.append({
            "_id": f"client_{i}",
            "name": f"Client {i}",
            "email": f"client{i}@example.com",
            "phone": f"+1{random.randint(1000000000, 9999999999)}",
            "birthday": datetime.now() - timedelta(days=random.randint(365*20, 365*60)),
            "enrollment_date": datetime.now() - timedelta(days=random.randint(1, 365)),
            "status": random.choice(["active", "inactive"])
        })
    db.clients.insert_many(clients)
    
    # Generate courses
    courses = []
    instructors = ["Alex Johnson", "Sam Wilson", "Taylor Smith", "Jordan Lee"]
    for i in range(1, 11):
        courses.append({
            "_id": f"course_{i}",
            "name": f"Course {i}",
            "instructor": random.choice(instructors),
            "description": f"Description for course {i}",
            "status": random.choice(["upcoming", "ongoing", "completed"])
        })
    db.courses.insert_many(courses)
    
    # Generate classes
    classes = []
    for i in range(1, 31):
        classes.append({
            "_id": f"class_{i}",
            "course_id": random.choice(courses)["_id"],
            "date_time": datetime.now() + timedelta(days=random.randint(1, 30)),
            "duration": random.choice([60, 90, 120]),
            "capacity": random.randint(10, 30),
            "attendees": random.sample(
                [c["_id"] for c in clients], 
                k=random.randint(5, 15)
            )
        })
    db.classes.insert_many(classes)
    
    # Generate orders and payments
    for i in range(1, 101):
        client_id = random.choice(clients)["_id"]
        amount = round(random.uniform(50, 500), 2)
        order_status = random.choice(["pending", "paid"])
        
        order = {
            "_id": f"order_{i}",
            "client_id": client_id,
            "service_id": random.choice(classes)["_id"],
            "amount": amount,
            "status": order_status,
            "created_at": datetime.now() - timedelta(days=random.randint(1, 90))
        }
        db.orders.insert_one(order)
        
        if order_status == "paid":
            payment = {
                "order_id": order["_id"],
                "amount": amount,
                "payment_date": order["created_at"] + timedelta(days=1)
            }
            db.payments.insert_one(payment)
    
    # Generate attendance
    for class_obj in classes:
        for client_id in class_obj["attendees"]:
            db.attendance.insert_one({
                "class_id": class_obj["_id"],
                "client_id": client_id,
                "attended": random.choice([True, False])
            })
    
    print("Mock data generation completed!")