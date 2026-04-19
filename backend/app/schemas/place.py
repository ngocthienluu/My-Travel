from pydantic import BaseModel, ConfigDict

class PlaceBase(BaseModel):
    name: str
    description: str | None = None
    latitude: str
    longitude: str

class PlaceCreate(PlaceBase):
    category_id: int

class PlaceResponse(PlaceBase):
    id: int
    user_id: int
    category_id: int
    model_config = ConfigDict(from_attributes=True)