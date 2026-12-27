from fastapi import FastAPI, exception_handlers
from models import LocationResponse, BulkResponse, BulkRequest
from exceptions import PincodeNotFoundException, InvalidPincodeException, pincode_not_found_exception_handler, invalid_pincode_exception_handler
from data import pincode_db

app = FastAPI(
  title="Lookup Pincode API",
  description="This API is used to lookup the details of a pincode like state, district, city, etc."
)

app.add_exception_handler(PincodeNotFoundException, pincode_not_found_exception_handler)
app.add_exception_handler(InvalidPincodeException, invalid_pincode_exception_handler)

@app.get("/")
def read_root():
  return {
    "message": "Lookup Pincode Server is running"
  }

@app.get("/pincode/{code}", response_model=LocationResponse)
def get_pincode_data(code: str):
  if len(code) != 6 or not code.isdigit():
    raise InvalidPincodeException(code, "Pincode must be a 6-digit number")
  if code not in pincode_db:
    raise PincodeNotFoundException(code)
  return pincode_db[code]

@app.post("/pincodes/bulk", response_model=BulkResponse)
def get_bulk_pincode_data(request: BulkRequest):
  results = []
  missing = []
  for pincode in request.pincodes:
    if len(pincode) != 6 or not pincode.isdigit():
      raise InvalidPincodeException(pincode, "Pincode must be a 6-digit number")
    if pincode in pincode_db:
      results.append(pincode_db[pincode])
    else:
      missing.append(pincode)
  
  return BulkResponse(
    found=len(results),
    not_found=len(missing),
    results=results,
    missing=missing
  )