from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime


# ==========================
# USER
# ==========================

class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)

class UserRead(UserBase):
    id: int


# ==========================
# GAME
# ==========================

class GameBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    genre: str = Field(..., min_length=1, max_length=50)

class GameCreate(GameBase):
    pass

class GameRead(GameBase):
    id: int


# ==========================
# TEAM
# ==========================

class TeamBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)

class TeamCreate(TeamBase):
    creator_id: int

class TeamRead(TeamBase):
    id: int
    creator_id: int
    members: List[UserRead] = []


# ==========================
# TEAM MEMBERSHIP (N:M)
# ==========================

class TeamMembershipBase(BaseModel):
    user_id: int
    team_id: int

class TeamMembershipCreate(TeamMembershipBase):
    pass

class TeamMembershipRead(TeamMembershipBase):
    id: int


# ==========================
# MATCH
# ==========================

class MatchBase(BaseModel):
    scheduled_at: datetime

class MatchCreate(MatchBase):
    game_id: int
    team1_id: int
    team2_id: int

class MatchRead(MatchBase):
    id: int
    game_id: int
    team1_id: int
    team2_id: int
