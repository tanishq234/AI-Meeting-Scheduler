import datetime
from typing import List

def send_confirmation_email(participants_details: List, meeting_time: datetime.datetime):
    emails = [p.email for p in participants_details]
    print("\n" + "="*40)
    print("--- SIMULATING SENDING CONFIRMATION EMAIL ---")
    print(f"To: {', '.join(emails)}")
    print(f"Subject: Meeting Confirmation")
    print(f"Body: Hello team,\n\nThis is a confirmation for our meeting scheduled for:\n  {meeting_time.strftime('%A, %B %d, %Y at %I:%M %p')}.\n\nBest,\nScheduler Bot")
    print("="*40 + "\n")
    return True