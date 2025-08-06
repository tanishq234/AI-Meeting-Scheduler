import datetime
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List

import database
import ai_analyzer
import Email_sender

app = FastAPI(title="PropVivo Meeting Scheduler API")

class MessageBase(BaseModel):
    content: str
class UserBase(BaseModel):
    name: str
    email: str

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/users/")
def create_user_endpoint(user: UserBase, db: Session = Depends(get_db)):
    return database.create_user(db=db, name=user.name, email=user.email)

@app.get("/users/")
def read_users_endpoint(db: Session = Depends(get_db)):
    return database.get_users(db)

@app.get("/messages/")
def read_messages_endpoint(db: Session = Depends(get_db)):
    return database.get_messages(db)

@app.post("/messages/")
def create_message_endpoint(user_id: int, message: MessageBase, db: Session = Depends(get_db)):
    return database.create_user_message(db=db, content=message.content, user_id=user_id)

@app.get("/meetings/")
def read_meetings_endpoint(db: Session = Depends(get_db)):
    return database.get_meetings(db)

@app.delete("/messages/{message_id}")
def delete_message_endpoint(message_id: int, db: Session = Depends(get_db)):
    result = database.delete_message(db=db, message_id=message_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Message not found")
    return result

@app.post("/schedule-meeting/")
def schedule_meeting_endpoint(db: Session = Depends(get_db)):
    try:
        messages_orm = database.get_messages(db)
        users_orm = database.get_users(db)
        agent = ai_analyzer.AI_Meeting_Agent(chat_history_orm=messages_orm, participants_orm=users_orm)
        result = agent.schedule_meeting()

        if result.get("status") == "success":
            details = result["details"]
            meeting_time_obj = datetime.datetime.fromisoformat(details['date_time'])
            database.create_meeting(db=db, topic=details['topic'], date_time=meeting_time_obj, participants=details['participants'])
            Email_sender.send_confirmation_email(participants_details=users_orm, meeting_time=meeting_time_obj)
        
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))