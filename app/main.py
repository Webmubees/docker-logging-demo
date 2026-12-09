
from fastapi import FastAPI
from app.logger import logger

app = FastAPI(title="Docker Logging Demo")


@app.get("/")
def home():
    logger.info("Home endpoint accessed")

    return {"message": "Docker Logging Demo is running"}


@app.post("/orders/{order_id}")
def create_order(order_id: int):
    logger.info(f"Creating order: {order_id}")

    if order_id < 0:
        logger.warning(f"Invalid order ID received: {order_id}")
        return {"error": "Invalid order ID"}

    logger.info(f"Order {order_id} created successfully")

    return {
        "message": "Order created successfully",
        "order_id": order_id
    }


@app.get("/simulate-error")
def simulate_error():
    try:
        result = 10 / 0
    except ZeroDivisionError:
        logger.exception("Unexpected error while processing request")

    return {"message": "Error simulation completed"}


@app.get("/simulate-db-failure")
def simulate_db_failure():
    logger.info("Attempting to connect to database")

    try:
        raise ConnectionError("Database server is unreachable")

    except ConnectionError:
        logger.exception("Database connection failed")

        return {
            "status": "failure",
            "message": "Database connection failed"
        }
