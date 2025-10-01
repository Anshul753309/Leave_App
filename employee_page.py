import streamlit as st
from database import create_connection
from datetime import datetime

def employee_dashboard(user):
    st.header(f"Welcome {user[1]} 👋")
    st.subheader("Apply for Leave")

    leave_type = st.selectbox("Leave Type", ["Sick", "Personal", "Official"])
    comment = st.text_area("Reason for Leave")
    if st.button("Submit Leave Request"):
        conn = create_connection()
        cur = conn.cursor()
        cur.execute('''
            INSERT INTO leave_requests (employee_id, date_applied, leave_type, comment)
            VALUES (?, ?, ?, ?)
        ''', (user[0], datetime.now().strftime("%Y-%m-%d"), leave_type, comment))
        conn.commit()
        conn.close()
        st.success("Leave request submitted!")

    st.subheader("Your Leave Requests")
    conn = create_connection()
    cur = conn.cursor()
    cur.execute('''
        SELECT date_applied, leave_type, comment, status FROM leave_requests
        WHERE employee_id = ?
        ORDER BY date_applied DESC
    ''', (user[0],))
    rows = cur.fetchall()
    conn.close()

    if rows:
        st.table(rows)
    else:
        st.info("No leave requests found.")
