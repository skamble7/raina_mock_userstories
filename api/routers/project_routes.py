from fastapi import APIRouter, HTTPException
from api.models.project import ProjectCreate
from api.dal import project_dal

router = APIRouter()

@router.get("/{project_name}/user-stories")
def get_user_stories(project_name: str):
    project = project_dal.get_project_by_name(project_name)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return {"user_stories": project["user_stories"]}

@router.post("/", response_model=dict)
def add_project(project: ProjectCreate):
    inserted_id = project_dal.create_project(project)
    return {"id": inserted_id}

@router.put("/{project_name}", response_model=dict)
def update_project(project_name: str, project: ProjectCreate):
    updated = project_dal.update_project(project_name, project.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="Project not found or not updated")
    return {"updated": True}

@router.delete("/{project_name}", response_model=dict)
def delete_project(project_name: str):
    deleted = project_dal.delete_project(project_name)
    if not deleted:
        raise HTTPException(status_code=404, detail="Project not found")
    return {"deleted": True}
