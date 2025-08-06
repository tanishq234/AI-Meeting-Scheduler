import streamlit as st
import requests
import pandas as pd
from datetime import datetime
import time

API_BASE_URL = "http://127.0.0.1:8000"

def get_users():
    return requests.get(f"{API_BASE_URL}/users/").json()

def get_messages():
    return requests.get(f"{API_BASE_URL}/messages/").json()

def post_message(user_id, content):
    if content:
        requests.post(f"{API_BASE_URL}/messages/?user_id={user_id}", json={"content": content})

def delete_message(message_id: int):
    requests.delete(f"{API_BASE_URL}/messages/{message_id}")

def schedule_meeting():
    return requests.post(f"{API_BASE_URL}/schedule-meeting/").json()

def get_meetings():
    return requests.get(f"{API_BASE_URL}/meetings/").json()

st.set_page_config(layout="wide")
st.title("🗓️ AI Meeting Scheduler")

if 'scheduling_disabled' not in st.session_state:
    st.session_state.scheduling_disabled = False

def reset_scheduler_state():
    st.session_state.scheduling_disabled = False

try:
    users = get_users()
    if not users:
        st.warning("No users were found in the database. Please run the `initial_data.py` script and then refresh this page.")
        st.stop()

        
    user_map = {user['id']: user['name'] for user in users}

except requests.exceptions.RequestException as e:
    st.error(f"FATAL: Cannot connect to the backend server at {API_BASE_URL}. Please ensure it is running. Error: {e}")
    st.stop()

selected_user_id = st.selectbox("Select current user:", options=list(user_map.keys()), format_func=lambda x: user_map[x])

st.header("💬 Group Conversation")
messages = get_messages()
for msg in messages:
    with st.container():
        user_name = user_map.get(msg['user_id'], "Unknown")
        ts = datetime.fromisoformat(msg['timestamp']).strftime('%H:%M')
        col1, col2 = st.columns([10, 2])
        col1.markdown(f"**{user_name}** <span style='font-size: 0.8em; color: grey;'>({ts})</span>: {msg['content']}", unsafe_allow_html=True)
        if msg['user_id'] == selected_user_id:
            if col2.button("Delete", key=f"delete_{msg['id']}", use_container_width=True):
                delete_message(msg['id'])
                reset_scheduler_state()
                st.rerun()

st.markdown("---")

st.header("✉️ Send a Message")
with st.form(key="new_message_form", clear_on_submit=True):
    new_message_content = st.text_input("Your message:")
    submitted = st.form_submit_button("Send")
    if submitted:
        post_message(selected_user_id, new_message_content)
        reset_scheduler_state()
        st.rerun()

st.markdown("---")
st.header("🤖 Meeting Agent")

if st.button("Analyze Chat & Schedule Meeting", key="schedule_button", disabled=st.session_state.scheduling_disabled):
    with st.spinner("AI Agent is processing the conversation..."):
        result = schedule_meeting()
        if result and result.get('status') == 'success':
            st.session_state.scheduling_disabled = True
            st.success(f"**Success!** {result['message']}")
            time.sleep(1) 
            st.rerun() 
        elif result and result.get('status') == 'follow-up':
            st.warning(f"**Follow-up Needed:** {result['message']}")
        else:
            st.error(f"Failed to schedule meeting: {result.get('message', 'Unknown error')}")

if st.session_state.scheduling_disabled:
    st.info("A meeting has been scheduled for this conversation. The button is now disabled to prevent duplicates.")
    if st.button("Reset & Schedule Another"):
        reset_scheduler_state()
        st.rerun()

st.markdown("---")
st.header("🗓️ Scheduled Meetings View")
meetings = get_meetings()
if not meetings:
    st.info("No meetings have been scheduled yet.")
else:
    meeting_data = [{"Status": "Scheduled", "Topic": m['topic'], "Scheduled Time": datetime.fromisoformat(m['date_time']).strftime('%A, %b %d, %Y at %I:%M %p'), "Participants": m['participants']} for m in meetings]
    df = pd.DataFrame(meeting_data)
    st.dataframe(df, use_container_width=True, hide_index=True)