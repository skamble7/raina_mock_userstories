from api.db.mongodb import db
from api.models.project import ProjectCreate
from bson import ObjectId

project_collection = db["projects"]

def get_project_by_name(name: str):
    proj = project_collection.find_one({"project_name": name})
    if proj:
        proj["id"] = str(proj["_id"])
        return proj
    return None

def create_project(project: ProjectCreate):
    result = project_collection.insert_one(project.dict())
    return str(result.inserted_id)

def update_project(name: str, data: dict):
    result = project_collection.update_one(
        {"project_name": name}, {"$set": data}
    )
    return result.modified_count

def delete_project(name: str):
    result = project_collection.delete_one({"project_name": name})
    return result.deleted_count
