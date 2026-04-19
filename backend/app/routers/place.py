from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Place, User
from app.schemas import PlaceCreate, PlaceResponse
from app.security import get_current_user

router = APIRouter(prefix="/places", tags=["places"])

# Create a new place
@router.post("/", response_model=PlaceResponse)
def create_place(
    data: PlaceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_place = Place(
        **data.model_dump(),
        user_id=current_user.id
    )

    db.add(new_place)
    db.commit()
    db.refresh(new_place)
    return new_place

# Get places for the current user
@router.get("/me", response_model=list[PlaceResponse])
def get_my_places(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    places = db.query(Place).filter(Place.user_id == current_user.id).all()
    return places

# Get all the places
@router.get("/", response_model=list[PlaceResponse])
def get_all_places(db: Session = Depends(get_db)):
    places = db.query(Place).all()
    return places


# Update a place
@router.put("/{place_id}", response_model=PlaceResponse)
def update_place(
    place_id: int,
    data: PlaceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Find the place by ID
    place_query = db.query(Place).filter(Place.id == place_id)
    place = place_query.first()

    if not place:
        raise HTTPException(status_code=404, detail="Place not found!!")
    
    # Check if the current user is the owner of the place
    if place.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="You are not authorized to update this place!!")
    
    place_query.update(data.model_dump(), synchronize_session=False)

    db.commit()
    db.refresh(place)

    return place



@router.delete("/{place_id}")
def delete_place(
    place_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Find the place by ID
    place_query = db.query(Place).filter(Place.id == place_id)
    place = place_query.first()

    # Check if the place exists
    if not place:
        raise HTTPException(status_code=404, detail="Place not found!!")
    
    # Check if the current user is the owner of the place
    if place.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="You are not authorized to delete this place!!")
    
    # Delete the place
    place_query.delete(synchronize_session=False)
    db.commit()

    return {"detail": "Place deleted successfully!!"}