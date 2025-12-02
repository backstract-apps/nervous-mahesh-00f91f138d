from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Workspaces(Base):
    __tablename__ = 'workspaces'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    owner_user_id = Column(Integer, primary_key=False )
    subscription_plan = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    workspace_id = Column(Integer, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Portfolios(Base):
    __tablename__ = 'portfolios'
    id = Column(Integer, primary_key=True, autoincrement=True )
    workspace_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    owner_user_id = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Projects(Base):
    __tablename__ = 'projects'
    id = Column(Integer, primary_key=True, autoincrement=True )
    workspace_id = Column(Integer, primary_key=False )
    portfolio_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    start_date = Column(Date, primary_key=False )
    end_date = Column(Date, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class WorkflowStatuses(Base):
    __tablename__ = 'workflow_statuses'
    id = Column(Integer, primary_key=True, autoincrement=True )
    project_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    order_index = Column(Integer, primary_key=False )
    is_complete_state = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Tasks(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True, autoincrement=True )
    project_id = Column(Integer, primary_key=False )
    assigned_user_id = Column(Integer, primary_key=False )
    status_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    priority = Column(String, primary_key=False )
    due_date = Column(Date, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Comments(Base):
    __tablename__ = 'comments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    task_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    content = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class TeamMemberships(Base):
    __tablename__ = 'team_memberships'
    user_id = Column(Integer, primary_key=True )
    project_id = Column(Integer, primary_key=True )
    role = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


