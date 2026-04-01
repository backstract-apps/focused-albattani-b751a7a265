

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d811f80a8ec949cfbe91764136929649-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUwMjMyNDksInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0N2ExLTM3MDEtNzg1My1hNDZlLThlMTg1ZGFiOTEzMCJdfSwicnciOnsibnMiOlsiMDE5ZDQ3YTEtMzcwMS03ODUzLWE0NmUtOGUxODVkYWI5MTMwIl19fSwicmlkIjoiY2UzMDU1MzAtOTQ0My00ZWJmLWFiNGMtNzgyODlmMzMwMGFmIn0.stxlpEBUy26Bcbld-xEV7gLDTsBhHORsARm_H0f32WXrYQVV4taC0pF6RZ0ZFf5MEDcLTZJdOIJ7CQbSebJbAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

