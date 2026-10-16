from fastapi import APIRouter, HTTPException, status, Path, Body

from app.schemas.users import UserCreate, UserResponse, UserUpdate
from app.db.memory import users_db

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("",
             response_model=UserResponse,
             status_code=status.HTTP_201_CREATED
             )
def create_user(user:UserCreate):
    # checking duplication of user
    for existing_user in users_db.values():
        if existing_user["email"] == user.email:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                details="User already exist"
                )
    user_id = max(users_db.keys(), default=0) + 1
    
    new_user = {
        "id": user_id,
        "name": user.name,
        "email": user.email,
        "role": "user",
        "is_active": True
    }
    
    users_db[user_id] = new_user
    
    return new_user



@router.get("",
            response_model=list[UserResponse],
            status_code=status.HTTP_200_OK)
def get_users():
    return list(users_db.values())


@router.get("/{user_id}",
            response_model=UserResponse,
            status_code=status.HTTP_200_OK
            )
def get_user(user_id: int = Path(gt=0)):
    user = users_db.get(user_id)
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return user


@router.patch(
    "/{user_id}",
    response_model=UserResponse)
def update_user(user_id: int = Path(gt=0),
                data: UserUpdate = Body(...)):
    
    user = users_db.get(user_id)
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    update_data = data.model_dump(exclude_unset=True, exclude_none=True)
    
    if "name" is update_data and update_data["name"] is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Name cannot be null"
        )
    
    user.update(update_data)
    
    return user


@router.delete("/{user_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id:int = Path(gt=0)):
    user = users_db.get(user_id)
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    del users_db[user_id]