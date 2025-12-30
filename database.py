

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c6c2336504c14e15814e8b67974b458c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjcwODE4MTQsInAiOnsicm9hIjp7Im5zIjpbIjUzZWY1YWFkLWU3MjgtNGVmNy1hNzJlLWZjODQ4NWEwMDRjYiJdfSwicnciOnsibnMiOlsiNTNlZjVhYWQtZTcyOC00ZWY3LWE3MmUtZmM4NDg1YTAwNGNiIl19fSwicmlkIjoiMzliYmYwZWEtYzNiOC00ZTg0LTk2MTgtMTRmN2Q1NGM0NGQyIn0.ZCWzaPK_vcVdjNKVZfq-FgOb-EIFDgkbXmqzan-Hu0GbRoAzA_t6aN3Mv5wZ7En0PxckdycUZikXpJG2iD6kCw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

