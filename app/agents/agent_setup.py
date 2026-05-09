from crewai import Agent, Task
from crewai.tools import tool
from app.tools.mongodb_tool import MongoDBTool
from app.tools.external_api import ExternalAPITool
from dotenv import load_dotenv
import os

load_dotenv()

# Initialize tools once (avoids multiple instances)
mongodb_tool = MongoDBTool()
api_tool = ExternalAPITool()

# Support Agent Tools
@tool("ClientSearchTool")
def client_search_tool(name: str = None, email: str = None, phone: str = None) -> str:
    """Search clients by name, email, or phone. Returns list of matching clients."""
    results = mongodb_tool.find_client(name=name, email=email, phone=phone)
    return str(results)

@tool("OrderSearchTool")
def order_search_tool(order_id: str = None, client_id: str = None, status: str = None) -> str:
    """Search orders by ID, client, or status. Returns order details."""
    results = mongodb_tool.find_orders(order_id, client_id, status)
    return str(results)

@tool("PaymentInfoTool")
def payment_info_tool(order_id: str) -> str:
    """Get payment details for an order. Returns payment history."""
    results = mongodb_tool.get_payments(order_id)
    return str(results)

@tool("CourseDiscoveryTool")
def course_discovery_tool(instructor: str = None, status: str = None) -> str:
    """Discover courses by instructor or status. Returns course listings."""
    results = mongodb_tool.get_courses(instructor, status)
    return str(results)

@tool("CreateClientTool")
def create_client_tool(client_data: dict) -> str:
    """Create new client record. Returns client ID."""
    result = api_tool.create_client(client_data)
    return f"Client created with ID: {result['client_id']}"

@tool("CreateOrderTool")
def create_order_tool(order_data: dict) -> str:
    """Create new order. Returns order ID."""
    result = api_tool.create_order(order_data)
    return f"Order created with ID: {result['order_id']}"

# Dashboard Agent Tools
@tool("RevenueMetricsTool")
def revenue_metrics_tool() -> str:
    """Get revenue metrics including total and outstanding payments."""
    results = mongodb_tool.get_revenue_metrics()
    return str(results)

@tool("ClientInsightsTool")
def client_insights_tool() -> str:
    """Get client insights including active/inactive counts and new clients."""
    results = mongodb_tool.get_client_metrics()
    return str(results)

@tool("ServiceAnalyticsTool")
def service_analytics_tool() -> str:
    """Get service analytics including enrollment trends and top services."""
    results = mongodb_tool.get_service_analytics()
    return str(results)

@tool("AttendanceReportsTool")
def attendance_reports_tool(class_id: str) -> str:
    """Get attendance reports for specific classes. Returns attendance percentage."""
    results = mongodb_tool.get_attendance_report(class_id)
    return str(results)

def create_support_agent():
    return Agent(
        role='Customer Support Specialist',
        goal='Handle service inquiries and client requests',
        backstory=(
            "You're an experienced support agent at a service-based company "
            "specializing in course and class management. Your expertise includes "
            "resolving client inquiries, checking order statuses, and creating new "
            "service requests."
        ),
        tools=[
            client_search_tool,
            order_search_tool,
            payment_info_tool,
            course_discovery_tool,
            create_client_tool,
            create_order_tool
        ],
        verbose=True,
        memory=True
    )

def create_dashboard_agent():
    return Agent(
        role='Business Intelligence Analyst',
        goal='Provide business insights and analytics',
        backstory=(
            "You're a data analyst specializing in business intelligence for "
            "educational service providers. You transform raw data into actionable "
            "insights for business owners."
        ),
        tools=[
            revenue_metrics_tool,
            client_insights_tool,
            service_analytics_tool,
            attendance_reports_tool
        ],
        verbose=True
    )