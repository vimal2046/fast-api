from fastapi import FastAPI, HTTPException, status
from typing import Any 
from app.schemas import Shipment

from pydantic import BaseModel

class User(BaseModel):
    name:str
    age:int

data = User(name="vimal",age=False)
print(data
      
      )
app =  FastAPI()
# New API's for the the learning

shipment_details = {
    1: {"id": 1, "content": "Mobile", "weight": 0.2, "status": "Ready to Ship"},
    2: {"id": 2, "content": "Laptop", "weight": 2.5, "status": "Out for Delivery"},
    3: {"id": 3, "content": "Headphones", "weight": 0.3, "status": "Delivered"},
    4: {"id": 4, "content": "Tablet", "weight": 0.6, "status": "In-transit"},
    5: {"id": 5, "content": "Monitor", "weight": 5.0, "status": "Out for Delivery"},
    6: {"id": 6, "content": "Keyboard", "weight": 0.8, "status": "Delivered"},
    7: {"id": 7, "content": "Mouse", "weight": 0.15, "status": "Ready to Ship"},
    8: {"id": 8, "content": "Smartwatch", "weight": 0.1, "status": "Out for Delivery"},
    9: {"id": 9, "content": "Speaker", "weight": 1.2, "status": "Delivered"},
    10: {"id": 10, "content": "Camera", "weight": 0.5, "status": "In-transit"}
}

@app.get("/shipment/{id}")
def shipment_status(id:int) -> dict[str, Any]:
    if id in shipment_details:
        details  = shipment_details[id]
        return {
         "details": details
        }
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The requested details not found for that id"
        )

@app.post("/shipment")
def shipment_new( data: Shipment):
        print("Data", data)
        
        new_id = max(shipment_details.keys()) + 1
        content = data.content
        weight = data.weight
        status = data.status
        shipment_details[new_id] = {
            "id":new_id,
            "content" : content,
            "weight" : weight,
            "status": status   
        }
        return{
            "msg":"Sucessfully updated",
            "data": shipment_details[new_id]
        }

@app.put("/shipment/{id}")
def shipment_replace(id:int,data:dict[Any, Any]):
    print("id----------->",id)
    print("dataaaa-------->",data)
    print(shipment_details.keys())
    if id not in shipment_details:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="not found q "
        )
    else:
        shipment_details[id] = {
            "id":id,
            "content" : data["content"],
            "weight" : data["weight"],
            "status" : data["status"]
        }
        return {
            "data": shipment_details[id]
        }

allowed_keys = {"weight","content","status"}
@app.patch("/shipment/{id}")
def shipment_update(id: int, data: dict[str, Any]):
    if id not in shipment_details:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shipment not found"
        )
    invalid_fields = set(data.keys()) - allowed_keys
    if invalid_fields:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid fields: {', '.join(invalid_fields)}"
        )
    shipment_details[id].update(data)
    return shipment_details[id]

@app.delete("/shipment/{id}")
def shipment_delete(id:int) -> dict[str, Any]:
    shipment_details.pop(id)
    raise HTTPException(
        status_code= status.HTTP_202_ACCEPTED,
        detail= " the file has be removed from your list"
    )

    