from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, EmailStr

# Auth
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: int

# User
class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    password: Optional[str] = None

class UserOut(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Dataset
class DatasetCreate(BaseModel):
    name: str

class DatasetOut(BaseModel):
    id: int
    name: str
    original_filename: str
    file_type: str
    num_rows: Optional[int]
    num_columns: Optional[int]
    columns: Optional[List[str]]
    created_at: datetime

    class Config:
        from_attributes = True

# Analysis
class CleaningOptions(BaseModel):
    handle_missing: Optional[str] = "ignore"  # ignore|drop|fill
    fill_value: Optional[Any] = None
    handle_duplicates: Optional[str] = "ignore"  # ignore|drop
    detect_outliers: Optional[bool] = False

class AnalysisRequest(BaseModel):
    dataset_id: int
    cleaning: Optional[CleaningOptions] = CleaningOptions()

class SummaryStats(BaseModel):
    numeric: Dict[str, Dict[str, float]]
    categorical: Dict[str, Dict[str, Any]]

class CorrelationRequest(BaseModel):
    dataset_id: int
    columns: Optional[List[str]] = None

class GroupByRequest(BaseModel):
    dataset_id: int
    by: List[str]
    agg: Dict[str, str]  # column -> agg func

class VisualizationRequest(BaseModel):
    dataset_id: int
    chart_type: str
    x: Optional[str] = None
    y: Optional[str] = None
    color: Optional[str] = None
    bins: Optional[int] = 10

class ReportRequest(BaseModel):
    dataset_id: int
    title: Optional[str] = "Analysis Report"
    include_summary: bool = True
    include_charts: bool = True