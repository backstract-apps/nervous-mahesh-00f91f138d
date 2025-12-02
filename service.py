from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_team_memberships(db: Session):

    query = db.query(models.TeamMemberships)

    team_memberships_all = query.all()
    team_memberships_all = (
        [new_data.to_dict() for new_data in team_memberships_all]
        if team_memberships_all
        else team_memberships_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_memberships_all": team_memberships_all},
    }
    return res


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def get_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    comments_one = query.first()

    comments_one = (
        (
            comments_one.to_dict()
            if hasattr(comments_one, "to_dict")
            else vars(comments_one)
        )
        if comments_one
        else comments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_one": comments_one},
    }
    return res


async def get_workspaces(db: Session):

    query = db.query(models.Workspaces)

    workspaces_all = query.all()
    workspaces_all = (
        [new_data.to_dict() for new_data in workspaces_all]
        if workspaces_all
        else workspaces_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_all": workspaces_all},
    }
    return res


async def get_comments(db: Session):

    query = db.query(models.Comments)

    comments_all = query.all()
    comments_all = (
        [new_data.to_dict() for new_data in comments_all]
        if comments_all
        else comments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_all": comments_all},
    }
    return res


async def get_workflow_statuses(db: Session):

    query = db.query(models.WorkflowStatuses)

    workflow_statuses_all = query.all()
    workflow_statuses_all = (
        [new_data.to_dict() for new_data in workflow_statuses_all]
        if workflow_statuses_all
        else workflow_statuses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workflow_statuses_all": workflow_statuses_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_portfolios(db: Session):

    query = db.query(models.Portfolios)

    portfolios_all = query.all()
    portfolios_all = (
        [new_data.to_dict() for new_data in portfolios_all]
        if portfolios_all
        else portfolios_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"portfolios_all": portfolios_all},
    }
    return res


async def get_projects(db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def get_team_memberships_user_id(db: Session, user_id: int):

    query = db.query(models.TeamMemberships)
    query = query.filter(and_(models.TeamMemberships.user_id == user_id))

    team_memberships_one = query.first()

    team_memberships_one = (
        (
            team_memberships_one.to_dict()
            if hasattr(team_memberships_one, "to_dict")
            else vars(team_memberships_one)
        )
        if team_memberships_one
        else team_memberships_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_memberships_one": team_memberships_one},
    }
    return res


async def get_workflow_statuses_id(db: Session, id: int):

    query = db.query(models.WorkflowStatuses)
    query = query.filter(and_(models.WorkflowStatuses.id == id))

    workflow_statuses_one = query.first()

    workflow_statuses_one = (
        (
            workflow_statuses_one.to_dict()
            if hasattr(workflow_statuses_one, "to_dict")
            else vars(workflow_statuses_one)
        )
        if workflow_statuses_one
        else workflow_statuses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workflow_statuses_one": workflow_statuses_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_workspaces_id(db: Session, id: int):

    query = db.query(models.Workspaces)
    query = query.filter(and_(models.Workspaces.id == id))

    workspaces_one = query.first()

    workspaces_one = (
        (
            workspaces_one.to_dict()
            if hasattr(workspaces_one, "to_dict")
            else vars(workspaces_one)
        )
        if workspaces_one
        else workspaces_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_one": workspaces_one},
    }
    return res


async def get_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def get_portfolios_id(db: Session, id: int):

    query = db.query(models.Portfolios)
    query = query.filter(and_(models.Portfolios.id == id))

    portfolios_one = query.first()

    portfolios_one = (
        (
            portfolios_one.to_dict()
            if hasattr(portfolios_one, "to_dict")
            else vars(portfolios_one)
        )
        if portfolios_one
        else portfolios_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"portfolios_one": portfolios_one},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    project_id: int = raw_data.project_id
    assigned_user_id: int = raw_data.assigned_user_id
    status_id: int = raw_data.status_id
    title: str = raw_data.title
    priority: str = raw_data.priority
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "due_date": due_date,
        "priority": priority,
        "status_id": status_id,
        "created_at": created_at,
        "project_id": project_id,
        "assigned_user_id": assigned_user_id,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    workspace_id: int = raw_data.workspace_id
    portfolio_id: int = raw_data.portfolio_id
    title: str = raw_data.title
    status: str = raw_data.status
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    end_date: datetime.date = convert_to_datetime(raw_data.end_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "status": status,
        "end_date": end_date,
        "created_at": created_at,
        "start_date": start_date,
        "portfolio_id": portfolio_id,
        "workspace_id": workspace_id,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def post_portfolios(db: Session, raw_data: schemas.PostPortfolios):
    workspace_id: int = raw_data.workspace_id
    name: str = raw_data.name
    owner_user_id: int = raw_data.owner_user_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "workspace_id": workspace_id,
        "owner_user_id": owner_user_id,
    }
    new_portfolios = models.Portfolios(**record_to_be_added)
    db.add(new_portfolios)
    db.commit()
    db.refresh(new_portfolios)
    portfolios_inserted_record = new_portfolios.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"portfolios_inserted_record": portfolios_inserted_record},
    }
    return res


async def post_team_memberships(db: Session, raw_data: schemas.PostTeamMemberships):
    user_id: int = raw_data.user_id
    project_id: int = raw_data.project_id
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "user_id": user_id,
        "created_at": created_at,
        "project_id": project_id,
    }
    new_team_memberships = models.TeamMemberships(**record_to_be_added)
    db.add(new_team_memberships)
    db.commit()
    db.refresh(new_team_memberships)
    team_memberships_inserted_record = new_team_memberships.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_memberships_inserted_record": team_memberships_inserted_record},
    }
    return res


async def post_comments(db: Session, raw_data: schemas.PostComments):
    task_id: int = raw_data.task_id
    user_id: int = raw_data.user_id
    content: str = raw_data.content
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "content": content,
        "task_id": task_id,
        "user_id": user_id,
        "created_at": created_at,
    }
    new_comments = models.Comments(**record_to_be_added)
    db.add(new_comments)
    db.commit()
    db.refresh(new_comments)
    comments_inserted_record = new_comments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_inserted_record": comments_inserted_record},
    }
    return res


async def post_workspaces(db: Session, raw_data: schemas.PostWorkspaces):
    name: str = raw_data.name
    owner_user_id: int = raw_data.owner_user_id
    subscription_plan: str = raw_data.subscription_plan
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "updated_at": updated_at,
        "owner_user_id": owner_user_id,
        "subscription_plan": subscription_plan,
    }
    new_workspaces = models.Workspaces(**record_to_be_added)
    db.add(new_workspaces)
    db.commit()
    db.refresh(new_workspaces)
    workspaces_inserted_record = new_workspaces.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_inserted_record": workspaces_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    workspace_id: int = raw_data.workspace_id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "workspace_id": workspace_id,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_workflow_statuses(db: Session, raw_data: schemas.PostWorkflowStatuses):
    project_id: int = raw_data.project_id
    name: str = raw_data.name
    order_index: int = raw_data.order_index
    is_complete_state: int = raw_data.is_complete_state
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "project_id": project_id,
        "order_index": order_index,
        "is_complete_state": is_complete_state,
    }
    new_workflow_statuses = models.WorkflowStatuses(**record_to_be_added)
    db.add(new_workflow_statuses)
    db.commit()
    db.refresh(new_workflow_statuses)
    workflow_statuses_inserted_record = new_workflow_statuses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "workflow_statuses_inserted_record": workflow_statuses_inserted_record
        },
    }
    return res


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    workspace_id: int = raw_data.workspace_id
    portfolio_id: int = raw_data.portfolio_id
    title: str = raw_data.title
    status: str = raw_data.status
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    end_date: datetime.date = convert_to_datetime(raw_data.end_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "end_date": end_date,
            "created_at": created_at,
            "start_date": start_date,
            "portfolio_id": portfolio_id,
            "workspace_id": workspace_id,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()
        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    assigned_user_id: int = raw_data.assigned_user_id
    status_id: int = raw_data.status_id
    title: str = raw_data.title
    priority: str = raw_data.priority
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "due_date": due_date,
            "priority": priority,
            "status_id": status_id,
            "created_at": created_at,
            "project_id": project_id,
            "assigned_user_id": assigned_user_id,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()
        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def put_portfolios_id(db: Session, raw_data: schemas.PutPortfoliosId):
    id: int = raw_data.id
    workspace_id: int = raw_data.workspace_id
    name: str = raw_data.name
    owner_user_id: int = raw_data.owner_user_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Portfolios)
    query = query.filter(and_(models.Portfolios.id == id))
    portfolios_edited_record = query.first()

    if portfolios_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "workspace_id": workspace_id,
            "owner_user_id": owner_user_id,
        }.items():
            setattr(portfolios_edited_record, key, value)

        db.commit()
        db.refresh(portfolios_edited_record)

        portfolios_edited_record = (
            portfolios_edited_record.to_dict()
            if hasattr(portfolios_edited_record, "to_dict")
            else vars(portfolios_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"portfolios_edited_record": portfolios_edited_record},
    }
    return res


async def put_team_memberships_user_id(
    db: Session, raw_data: schemas.PutTeamMembershipsUserId
):
    user_id: int = raw_data.user_id
    project_id: int = raw_data.project_id
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.TeamMemberships)
    query = query.filter(and_(models.TeamMemberships.user_id == user_id))
    team_memberships_edited_record = query.first()

    if team_memberships_edited_record:
        for key, value in {
            "role": role,
            "user_id": user_id,
            "created_at": created_at,
            "project_id": project_id,
        }.items():
            setattr(team_memberships_edited_record, key, value)

        db.commit()
        db.refresh(team_memberships_edited_record)

        team_memberships_edited_record = (
            team_memberships_edited_record.to_dict()
            if hasattr(team_memberships_edited_record, "to_dict")
            else vars(team_memberships_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_memberships_edited_record": team_memberships_edited_record},
    }
    return res


async def put_comments_id(db: Session, raw_data: schemas.PutCommentsId):
    id: int = raw_data.id
    task_id: int = raw_data.task_id
    user_id: int = raw_data.user_id
    content: str = raw_data.content
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))
    comments_edited_record = query.first()

    if comments_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "task_id": task_id,
            "user_id": user_id,
            "created_at": created_at,
        }.items():
            setattr(comments_edited_record, key, value)

        db.commit()
        db.refresh(comments_edited_record)

        comments_edited_record = (
            comments_edited_record.to_dict()
            if hasattr(comments_edited_record, "to_dict")
            else vars(comments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_edited_record": comments_edited_record},
    }
    return res


async def put_workflow_statuses_id(
    db: Session, raw_data: schemas.PutWorkflowStatusesId
):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    name: str = raw_data.name
    order_index: int = raw_data.order_index
    is_complete_state: int = raw_data.is_complete_state
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.WorkflowStatuses)
    query = query.filter(and_(models.WorkflowStatuses.id == id))
    workflow_statuses_edited_record = query.first()

    if workflow_statuses_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "project_id": project_id,
            "order_index": order_index,
            "is_complete_state": is_complete_state,
        }.items():
            setattr(workflow_statuses_edited_record, key, value)

        db.commit()
        db.refresh(workflow_statuses_edited_record)

        workflow_statuses_edited_record = (
            workflow_statuses_edited_record.to_dict()
            if hasattr(workflow_statuses_edited_record, "to_dict")
            else vars(workflow_statuses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workflow_statuses_edited_record": workflow_statuses_edited_record},
    }
    return res


async def put_workspaces_id(db: Session, raw_data: schemas.PutWorkspacesId):
    id: int = raw_data.id
    name: str = raw_data.name
    owner_user_id: int = raw_data.owner_user_id
    subscription_plan: str = raw_data.subscription_plan
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Workspaces)
    query = query.filter(and_(models.Workspaces.id == id))
    workspaces_edited_record = query.first()

    if workspaces_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "updated_at": updated_at,
            "owner_user_id": owner_user_id,
            "subscription_plan": subscription_plan,
        }.items():
            setattr(workspaces_edited_record, key, value)

        db.commit()
        db.refresh(workspaces_edited_record)

        workspaces_edited_record = (
            workspaces_edited_record.to_dict()
            if hasattr(workspaces_edited_record, "to_dict")
            else vars(workspaces_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_edited_record": workspaces_edited_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    workspace_id: int = raw_data.workspace_id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "workspace_id": workspace_id,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def delete_portfolios_id(db: Session, id: int):

    query = db.query(models.Portfolios)
    query = query.filter(and_(models.Portfolios.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        portfolios_deleted = record_to_delete.to_dict()
    else:
        portfolios_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"portfolios_deleted": portfolios_deleted},
    }
    return res


async def delete_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_workflow_statuses_id(db: Session, id: int):

    query = db.query(models.WorkflowStatuses)
    query = query.filter(and_(models.WorkflowStatuses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        workflow_statuses_deleted = record_to_delete.to_dict()
    else:
        workflow_statuses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workflow_statuses_deleted": workflow_statuses_deleted},
    }
    return res


async def delete_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        comments_deleted = record_to_delete.to_dict()
    else:
        comments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_deleted": comments_deleted},
    }
    return res


async def delete_team_memberships_user_id(db: Session, user_id: int):

    query = db.query(models.TeamMemberships)
    query = query.filter(and_(models.TeamMemberships.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        team_memberships_deleted = record_to_delete.to_dict()
    else:
        team_memberships_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_memberships_deleted": team_memberships_deleted},
    }
    return res


async def delete_workspaces_id(db: Session, id: int):

    query = db.query(models.Workspaces)
    query = query.filter(and_(models.Workspaces.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        workspaces_deleted = record_to_delete.to_dict()
    else:
        workspaces_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_deleted": workspaces_deleted},
    }
    return res
