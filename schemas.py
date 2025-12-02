from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Workspaces(BaseModel):
    name: Optional[str]=None
    owner_user_id: Optional[int]=None
    subscription_plan: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadWorkspaces(BaseModel):
    name: Optional[str]=None
    owner_user_id: Optional[int]=None
    subscription_plan: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    workspace_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    workspace_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Portfolios(BaseModel):
    workspace_id: Optional[int]=None
    name: Optional[str]=None
    owner_user_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadPortfolios(BaseModel):
    workspace_id: Optional[int]=None
    name: Optional[str]=None
    owner_user_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    workspace_id: Optional[int]=None
    portfolio_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None


class ReadProjects(BaseModel):
    workspace_id: Optional[int]=None
    portfolio_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class WorkflowStatuses(BaseModel):
    project_id: Optional[int]=None
    name: Optional[str]=None
    order_index: Optional[int]=None
    is_complete_state: Optional[int]=None
    created_at: Optional[Any]=None


class ReadWorkflowStatuses(BaseModel):
    project_id: Optional[int]=None
    name: Optional[str]=None
    order_index: Optional[int]=None
    is_complete_state: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    status_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None


class ReadTasks(BaseModel):
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    status_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None


class ReadComments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TeamMemberships(BaseModel):
    user_id: int
    project_id: int
    role: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTeamMemberships(BaseModel):
    user_id: int
    project_id: int
    role: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTasks(BaseModel):
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    status_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    workspace_id: Optional[int]=None
    portfolio_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPortfolios(BaseModel):
    workspace_id: Optional[int]=None
    name: Optional[str]=None
    owner_user_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTeamMemberships(BaseModel):
    user_id: int = Field(...)
    project_id: int = Field(...)
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostWorkspaces(BaseModel):
    name: Optional[str]=None
    owner_user_id: Optional[int]=None
    subscription_plan: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    workspace_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostWorkflowStatuses(BaseModel):
    project_id: Optional[int]=None
    name: Optional[str]=None
    order_index: Optional[int]=None
    is_complete_state: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: int = Field(...)
    workspace_id: Optional[int]=None
    portfolio_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    status_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPortfoliosId(BaseModel):
    id: int = Field(...)
    workspace_id: Optional[int]=None
    name: Optional[str]=None
    owner_user_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTeamMembershipsUserId(BaseModel):
    user_id: int = Field(...)
    project_id: int = Field(...)
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: int = Field(...)
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutWorkflowStatusesId(BaseModel):
    id: int = Field(...)
    project_id: Optional[int]=None
    name: Optional[str]=None
    order_index: Optional[int]=None
    is_complete_state: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutWorkspacesId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    owner_user_id: Optional[int]=None
    subscription_plan: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    workspace_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTeamMembershipsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_team_memberships_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetWorkflowStatusesIdQueryParams(BaseModel):
    """Query parameter validation for get_workflow_statuses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWorkspacesIdQueryParams(BaseModel):
    """Query parameter validation for get_workspaces_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPortfoliosIdQueryParams(BaseModel):
    """Query parameter validation for get_portfolios_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePortfoliosIdQueryParams(BaseModel):
    """Query parameter validation for delete_portfolios_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWorkflowStatusesIdQueryParams(BaseModel):
    """Query parameter validation for delete_workflow_statuses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTeamMembershipsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_team_memberships_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteWorkspacesIdQueryParams(BaseModel):
    """Query parameter validation for delete_workspaces_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
