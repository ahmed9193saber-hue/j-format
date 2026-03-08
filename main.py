import json
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

# Initialize the FastAPI application
app = FastAPI()

# Tell FastAPI where to find our CSS and JS files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Define the structure of the data we expect from the user
class JsonRequest(BaseModel):
    data: str

# Route to serve the main HTML page
@app.get("/")
async def read_index():
    return FileResponse('templates/index.html')

# The logic to format (beautify) JSON
@app.post("/format")
async def format_json(request: JsonRequest):
    try:
        # Step 1: Convert the string into a Python object (Validation)
        parsed_data = json.loads(request.data)
        # Step 2: Convert it back to a string with pretty indentation
        formatted_data = json.dumps(parsed_data, indent=4)
        return {"status": "success", "result": formatted_data}
    except Exception:
        # If the JSON is invalid, return an error message
        raise HTTPException(status_code=400, detail="Invalid JSON! Please check your syntax.")

# The logic to minify (compress) JSON
@app.post("/minify")
async def minify_json(request: JsonRequest):
    try:
        parsed_data = json.loads(request.data)
        # Convert to string without any spaces or newlines
        minified_data = json.dumps(parsed_data, separators=(',', ':'))
        return {"status": "success", "result": minified_data}
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON! Cannot minify.")