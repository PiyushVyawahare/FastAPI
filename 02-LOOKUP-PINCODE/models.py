from pydantic import BaseModel, field_validator

class PincodeRequest(BaseModel):
  pincode: str
  @field_validator("pincode")
  @classmethod
  def validate_pincode(cls, v):
    if len(v) != 6 or not v.isdigit():
      raise ValueError("Pincode must be a 6-digit number")
    return v

class LocationResponse(BaseModel):
  pincode: str
  state: str
  district: str
  city: str

class BulkRequest(BaseModel):
  pincodes: list[str]

  @field_validator("pincodes")
  @classmethod
  def validate_pincodes(cls, v):
    if not v:
      raise ValueError("Pincodes list cannot be empty")
    for pincode in v:
      if len(pincode) != 6 or not pincode.isdigit():
        raise ValueError(f"Pincode is invalid. It must be a 6-digit number.")
    return v

class BulkResponse(BaseModel):
  status: str = "success"
  found: int
  not_found: int
  results: list[LocationResponse]
  missing: list[str]