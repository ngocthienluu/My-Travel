from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.category import Category
from app.schemas import CategoryCreate, CategoryResponse
from app.security import get_current_user

router = APIRouter(prefix="/categories", tags=["categories"])

# Create a new category
@router.post("/", response_model=CategoryResponse)
def create_category(
    data: CategoryCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    new_category = Category(
        **data.model_dump(),
        user_id=current_user.id
    )

    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category



# Get categories for the current user
@router.get("/me", response_model=list[CategoryResponse])
def get_my_categories(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    categories = db.query(Category).filter(Category.user_id == current_user.id).all()
    return categories   


@router.put("/{category_id}", response_model=CategoryResponse)
def update_category(
    category_id: int,
    data: CategoryCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    # Find the category by ID
    category_query = db.query(Category).filter(Category.id == category_id)
    category = category_query.first()

    if not category:
        raise HTTPException(status_code=404, detail="Category not found!!")
    
    # Check if the current user is the owner of the category
    if category.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="You are not authorized to update this category!!")
    
    # Update the category with new data
    category_query.update(data.model_dump(), synchronize_session=False)
    db.commit()
    db.refresh(category)
   
    return category


# Delete a category (and all places inside it)
@router.delete("/{category_id}")
def delete_category(
    category_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    # Find the category by ID
    category_query = db.query(Category).filter(Category.id == category_id)
    category = category_query.first()

    if not category:
        raise HTTPException(status_code=404, detail="Category not found!!")
    
    # Check if the current user is the owner of the category
    if category.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="You are not authorized to delete this category!!")
    
    category_query.delete(synchronize_session=False)
    db.commit()
   
    return {"detail": f"Đã xóa danh mục '{category.name}' và toàn bộ địa điểm bên trong!"}