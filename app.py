import streamlit as st
from engine import register, review

st.set_page_config(page_title='Event RSVP Automation Demo', page_icon='📋')
st.title('Event RSVP Automation Demo')
st.caption('Classroom prototype • synthetic records only • no real event registrations')
st.info('Use invented names and @example.com email addresses. Records and controls are isolated to this browser session and may reset on reload. Reviewer controls are a simulation, not real authentication.')
for key in ('records', 'logs'):
    if key not in st.session_state:
        st.session_state[key] = []
records, logs = st.session_state.records, st.session_state.logs
with st.sidebar:
    st.header('Organizer demo controls')
    enabled = st.checkbox('Automation enabled', value=True)
    capacity = 2
    st.write('Event capacity: 2 (fixed for testing)')
    if st.button('Reset demo records'):
        records.clear()
        logs.clear()
        st.session_state.pop('feedback', None)
        st.session_state.pop('review_feedback', None)
        st.rerun()
if not enabled:
    st.warning('Automation is paused. New registrations and review updates are blocked.')
with st.form('rsvp'):
    st.subheader('Submit registration')
    name = st.text_input('Demo name')
    email = st.text_input('Demo email (e.g. alex@example.com)')
    exception = st.checkbox('Special request requiring organizer review')
    if st.form_submit_button('Submit RSVP'):
        st.session_state.feedback = register(records, logs, name, email, exception, enabled, capacity)
if 'feedback' in st.session_state:
    st.write('Latest registration result:', st.session_state.feedback)
st.subheader('Organizer review simulation')
pending = [r['email'] for r in records if r['status'] == 'Human review']
if pending:
    with st.form('review'):
        selected = st.selectbox('Pending request', pending)
        decision = st.radio('Organizer decision', ['Approve', 'Decline'])
        if st.form_submit_button('Apply review decision'):
            st.session_state.review_feedback = review(records, logs, selected, decision == 'Approve', enabled, capacity)
            st.rerun()
else:
    st.write('No pending requests.')
if 'review_feedback' in st.session_state:
    st.write('Latest review result:', st.session_state.review_feedback)
st.subheader('Registration dashboard')
a, b, c = st.columns(3)
a.metric('Confirmed', sum(r['status'] == 'Confirmed' for r in records))
b.metric('Waitlisted', sum(r['status'] == 'Waitlisted' for r in records))
c.metric('Human review', sum(r['status'] == 'Human review' for r in records))
if records:
    st.dataframe(records, use_container_width=True, hide_index=True)
else:
    st.write('No registrations yet.')
st.subheader('Audit log (session only)')
if logs:
    st.dataframe(logs, use_container_width=True, hide_index=True)
else:
    st.write('No actions yet.')
