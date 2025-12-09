import os
from typing import List
from pydantic import BaseSettings, Field
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    SQLALCHEMY_DATABASE_URI: str = Field(..., env="DATABASE_URL")
    SECRET_KEY: str = Field(...)
    ALGORITHM: str = Field(default="HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=60)
    NEO4J_URI: str = Field(...)
    NEO4J_USER: str = Field(...)
    NEO4J_PASSWORD: str = Field(...)
    OAUTH2_CLIENT_ID: str = Field(...)
    OAUTH2_CLIENT_SECRET: str = Field(...)
    OAUTH2_AUTH_URL: str = Field(...)
    OAUTH2_TOKEN_URL: str = Field(...)
    ENV: str = Field(default="development")
    TRUSTED_HOSTS: str = Field(default="localhost,127.0.0.1")
    
    class Config:
        case_sensitive = False

settings = Settings()
