from fastapi import FastAPI, HTTPException
from models import OrderCreate
from supabase_client import supabase
import uuid

app = FastAPI()


@app.post("/api/orders")
async def create_order(order: OrderCreate):

    try:
        
        order_id = str(uuid.uuid4())

        
        order_payload = {
            "order_id": order_id,
            "customer_name": order.customer_name,
            "customer_email": order.customer_email,
            "customer_phone": order.customer_phone,
            "delivery_address": order.delivery_address,
        }

        res_order = supabase.table("orders").insert(order_payload).execute()

        if res_order.data is None:
            raise HTTPException(status_code=500, detail="Failed to insert order")

        
        items_payload = [
            {
                "order_id": order_id,
                "product_name": item.product_name,
                "quantity": item.quantity,
                "unit_price": item.unit_price,
            }
            for item in order.items
        ]

        res_items = supabase.table("order_items").insert(items_payload).execute()

        if res_items.data is None:
            raise HTTPException(status_code=500, detail="Failed to insert order items")

        return {
            "status": "success",
            "order_id": order_id,
            "message": "Order created successfully"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
@app.get("/api/orders")
def get_all_orders():
    try:
        
        orders_res = supabase.table("orders").select("*").execute()

        if orders_res.data is None:
            return []

        orders = orders_res.data

        
        items_res = supabase.table("order_items").select("*").execute()
        items = items_res.data or []

        
        order_dict = {}
        for order in orders:
            order_id = order["order_id"]
            order_dict[order_id] = {
                "order_id": order_id,
                "customer_name": order["customer_name"],
                "customer_email": order["customer_email"],
                "customer_phone": order["customer_phone"],
                "delivery_address": order["delivery_address"],
                "items": []
            }

        for item in items:
            order_dict[item["order_id"]]["items"].append({
                "product_name": item["product_name"],
                "quantity": item["quantity"],
                "unit_price": item["unit_price"]
            })

        return list(order_dict.values())

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))