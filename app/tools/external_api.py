import requests
from fastapi import HTTPException
from app.models.schemas import Client, Order
from typing import Dict

class ExternalAPITool:
    def __init__(self, api_base_url: str = "https://api.serviceplatform.com/v1"):
        self.api_base_url = api_base_url
    
    def create_client(self, client_data: Dict) -> Dict:
        response = requests.post(
            f"{self.api_base_url}/clients",
            json=client_data,
            headers={"Content-Type": "application/json"}
        )
        if response.status_code != 201:
            raise HTTPException(
                status_code=response.status_code,
                detail=f"API error: {response.text}"
            )
        return response.json()
    
    def create_order(self, order_data: Dict) -> Dict:
        response = requests.post(
            f"{self.api_base_url}/orders",
            json=order_data,
            headers={"Content-Type": "application/json"}
        )
        if response.status_code != 201:
            raise HTTPException(
                status_code=response.status_code,
                detail=f"API error: {response.text}"
            )
        return response.json()