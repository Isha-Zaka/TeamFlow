from datetime import timezone, datetime
from fastapi import APIRouter, HTTPException, status, Path, Body

from app.schemas.projects import ProductCreate, ProjectResponse, ProjectUpdate
from app.db.memory import users_db, projects_db

router = APIRouter(prefix="/projects", tags=["projects"])



@router.post("",
             response_model=ProjectResponse,
             status_code=status.HTTP_201_CREATED)
def create_project(data: ProductCreate):
    
    creator = users_db.get(data.created_by)
    
    if creator is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project Creator not found"
        )
    
    # generate project id
    project_id = max(projects_db.keys(), default=0) + 1

    # create project record
    new_project = {
        "id": project_id,
        "name": data.name,
        "description": data.description,
        "status": "active",
        "created_by": data.created_by,
        "created_at": datetime.now(timezone.utc)
    }
    
    #store project info in db
    projects_db[project_id] = new_project
    
    return new_project


@router.get("",
            response_model=list[ProjectResponse],
            status_code=status.HTTP_200_OK)
def get_projects():
    return list(projects_db.values())


@router.get("/{project_id}",
            response_model=ProductCreate,
            status_code=status.HTTP_200_OK)
def get_project(project_id: int = Path(gt=0)):
    
    project = projects_db.get(project_id)
    
    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    
    return project


@router.patch("/{project_id}",
              response_model=ProjectResponse,
              status_code=status.HTTP_201_CREATED)
def update_project(project_id: int = Path(gt=0),
                   data:ProjectUpdate=Body(...)):
    
    project = projects_db.get(project_id)
    
    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            details = "Project not found"
        )
        
    updated_data = data.model_dump(exclude_unset=True, exclude_none=True)
    
    for field in ("name", "status"):
        if field in updated_data and updated_data[field] is None:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                details=f"{field} cannot be null"
            )
    
    project.update(updated_data)
    
    return project


@router.delete(
    "/{project_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_project(
    project_id: int = Path(gt=0)
):
    project = projects_db.get(project_id)

    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    del projects_db[project_id]
    return {"delete": True}