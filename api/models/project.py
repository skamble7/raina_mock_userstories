from pydantic import BaseModel, Field
from typing import List, Optional


class UserStoryBase(BaseModel):
    key: int
    summary: str
    description: str
    acceptance_criteria: str
    state: str


class UserStory(UserStoryBase):
    id: Optional[str] = None  # For possible future extension


class ProjectBase(BaseModel):
    project_name: str = Field(..., description="Name of the project")


class ProjectCreate(ProjectBase):
    user_stories: List[UserStoryBase]


class Project(ProjectBase):
    id: Optional[str] = None
    user_stories: List[UserStory]
