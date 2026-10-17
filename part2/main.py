from fastapi import FastAPI
from router import products

# Create the application instance
app = FastAPI()

# Router to product endpoints
app.include_router(products.router)


# Define a GET route for the root URL
@app.get("/")
def read_root():
    mensaje = "Primer clase de FastAPI"
    return {"message": mensaje}