

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-fc708e1df3964d91855cf0a2f8fc1136-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY1NTcwOTMsInAiOnsicm9hIjp7Im5zIjpbIjhiZDJhNDMzLWIyNmMtNDA5MC1iMjg2LTBiZTYwMzU0YzFlYiJdfSwicnciOnsibnMiOlsiOGJkMmE0MzMtYjI2Yy00MDkwLWIyODYtMGJlNjAzNTRjMWViIl19fSwicmlkIjoiNDhjYTliNGQtMmJiMi00YTAxLWFhYjAtNTY5MTc1ZGFiNzM3In0.IPc0UTjF5wCza3e2AI3Sehp-WMKOejDDVfvBp5IJq7m7DXFlTUHZMdw9pwW06gYKRpSCfOuwc15o_rYiC41lAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

