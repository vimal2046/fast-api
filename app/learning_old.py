from fastapi import FastAPI, HTTPException, status
from typing import Any

app =  FastAPI()



contacts = {
    1:{
        "id" : "1",
        "name" : "Vimal",
        "City" : "Erode",
        "Pincode" : "638494"
    },
    2:{
        "id" : "2",
        "name" : "Raj",
        "City" : "Chennai",
        "Pincode" : "600001"
    },
    3:{
        "id" : "3",
        "name" : "Priya",
        "City" : "Bangalore",
        "Pincode" : "560001"
    },
    4:{
        "id" : "4",
        "name" : "Arjun",
        "City" : "Hyderabad",
        "Pincode" : "500001"
    },
    5:{
        "id" : "5",
        "name" : "Deepa",
        "City" : "Pune",
        "Pincode" : "411001"
    },
    6:{
        "id" : "6",
        "name" : "Aman",
        "City" : "Mumbai",
        "Pincode" : "400001"
    },
    7:{
        "id" : "7",
        "name" : "Sneha",
        "City" : "Delhi",
        "Pincode" : "110001"
    },
    8:{
        "id" : "8",
        "name" : "Rahul",
        "City" : "Kolkata",
        "Pincode" : "700001"
    },
    9:{
        "id" : "9",
        "name" : "Anjali",
        "City" : "Jaipur",
        "Pincode" : "302001"
    },
    10:{
        "id" : "10",
        "name" : "Vikram",
        "City" : "Ahmedabad",
        "Pincode" : "380001"
    },
    11:{
        "id" : "11",
        "name" : "Neha",
        "City" : "Surat",
        "Pincode" : "395001"
    }
}

@app.get("/")
def default():
    return {
        "status" : "Give any valid parameters"
    }

@app.get("/shipment")
def get_shipment():
    return {
        "item" : "Table",
        "status" : "Out for Delivery"
    }
    
@app.get("/order_status")
def order_status():
    return {
        "status" : "Expected to be delecered tmr"
    }

@app.get("/test")
def test():
        return{
            "status" : "Testing get"
        }
        

app.get("/addition")
def add(a:int, b:int) -> float:
    result = a + b
    return result


num:int

phno:list[int]= [111,221,212,32,4343]

tups:tuple[int, ...] = (32,32,32,32,32)

shipment:dict[str,Any] = {
    "id" : 32,
    "name" : "vimal",
    "amt" : 23.2
}


class City:
    def __init__(self, name, city):
        self.name = name
        self.city = city
        pass
    
    
newCity = City("vimal", "erode")

newReg : tuple[City, Any] = (newCity,34) 

def fence(func):
    def wrapper():
        print('- - ' * 10)
        func()
        print('- - ' * 10)
    return wrapper

@fence
def log():
    print("Decororation is going to be applied")

log()


def welcome_msg(funct):
    def wrapper():
        print("Welcome Mf's")
        funct()
        print("Your job is done here")
    return wrapper


@welcome_msg
def testing():
    print("this fucntion is decorated")


testing()
        
        
@app.get("/location/ooty")
def location_type():
   return{
       "Ooty" : "The Queen of Hills"
   } 
   
@app.get("/location/{id}")
def get_location(id:int) -> dict[str, Any]:
    return{
        "id" : id,
        "city": "Erode"
    }
    
@app.get("/contacts/id")
def contact() -> dict[Any, Any]:
    id = max(contacts.keys())
    return contacts[id]

@app.get("/contacts/id")
def contact_details(id:int) -> dict[Any, Any]:
    if id in contacts:
        return contacts[id]
    else:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "Order not found"
        )
@app.get("/filter")
def page_filter(id:int,category:str | None = "oombi") -> dict[Any, Any]:
    if id not in contacts:
        raise HTTPException( 
            status_code = status.HTTP_404_NOT_FOUND,
            detail="Id not found"
        )
    return{
        "contact details" : contacts[id],
        "category": category
    }
    
    
@app.post('/contacts')
def add_contacts(type:str, data:dict[str, Any]) -> dict[str, Any]:
    name = data["name"]
    city = data["city"]
    pincode = data["pincode"]
    
    new_id = max(contacts.keys())  + 1
    id = str(new_id)
    
    if any(contact["name"] == name for contact in contacts.values()):
        raise HTTPException(
            status_code= status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail= "Name Already Exists"
        )
    
    contacts[new_id] = {
        "id" :id ,
        "name" : name,
        "City" : city,
        "Pincode": pincode
    }
    
    return {
        "id": new_id,
        "type": type
    }
        

@app.post("/shipment_update1/{id_type}")
def shipment_update1(id_type:int, name:str)->dict[str, Any]:
    return {
        "Id Type" : id_type,
        "name" : name
    }
    

@app.put("/update")
def update_contact(id:int,name:str,pincode:str,city:str, status_code = status.HTTP_200_OK)->dict[str, Any]:
    contacts[id] = {
        "name":name,
        "city" : city,
        "pincode": pincode
        }
    return {
        "Status" : status.HTTP_200_OK,
        "detail" : "Updated Successfully",
        "Updated Details" : contacts[id]
    }
    
@app.get("/vimal/{id}")
def get_Status(id:int)->dict[str,int]:
    return{
        "given id" : id
    }