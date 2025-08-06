import re
from collections import Counter
import datetime
from typing import List

class AI_Meeting_Agent:
    def __init__(self, chat_history_orm: List, participants_orm: List):
        self.chat_history_orm = chat_history_orm
        self.participants_orm = participants_orm
        self.participant_names = [p.name for p in participants_orm]

    def _extract_potential_times(self):
        time_pattern = re.compile(r'\b(\d{1,2}(?::\d{2})?\s?(?:AM|PM|am|pm))\b')
        day_pattern = re.compile(r'\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b', re.IGNORECASE)
        potential_slots = []
        for msg in self.chat_history_orm:
            times = time_pattern.findall(msg.content)
            days = day_pattern.findall(msg.content)
            if times and days:
                for day in days:
                    for time in times:
                        potential_slots.append(f"{day.capitalize()} at {time.upper()}")
        return potential_slots

    def schedule_meeting(self):
        intent_keywords = ['schedule', 'meeting', 'sync-up', 'call', 'connect']
        has_intent = any(keyword in msg.content.lower() for msg in self.chat_history_orm for keyword in intent_keywords)
        if not has_intent:
            return {"status": "failed", "message": "No clear intent to schedule a meeting was found."}

        potential_slots = self._extract_potential_times()
        if not potential_slots:
            return {"status": "follow-up", "message": "I see the intent to meet, but no specific times were proposed. Please suggest some times."}

        slot_counts = Counter(potential_slots)
        majority_threshold = len(self.participants_orm) / 2.0
        best_slot, count = slot_counts.most_common(1)[0]
        
        if count > majority_threshold:
            try:
                day_map = {day: i for i, day in enumerate(['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday'])}
                day_str, time_str = best_slot.lower().split(' at ')
                now = datetime.datetime.now()
                current_weekday = now.weekday()
                day_offset = (day_map[day_str] - current_weekday + 7) % 7
                if day_offset == 0: day_offset = 7
                meeting_date = now + datetime.timedelta(days=day_offset)
                t = datetime.datetime.strptime(time_str.replace(" ", ""), '%I%p')
                final_datetime = meeting_date.replace(hour=t.hour, minute=t.minute, second=0, microsecond=0)
                return {"status": "success", "message": "Meeting scheduled successfully!", "details": {"topic": "Team Sync-up from Chat", "date_time": final_datetime.isoformat(), "participants": ", ".join(self.participant_names)}}
            except Exception as e:
                return {"status": "failed", "message": f"Error parsing the final date: {e}"}
        else:
            return {"status": "follow-up", "message": f"A potential time was found ({best_slot}), but there isn't a majority agreement yet. Please confirm."}