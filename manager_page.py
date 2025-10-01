import streamlit as st
from database import create_connection

def manager_dashboard(user):
    st.header(f"Welcome {user[1]} 👋")
    st.subheader("Leave Requests from Your Employees")

    conn = create_connection()
    cur = conn.cursor()
    cur.execute('''
        SELECT lr.id, u.name, lr.date_applied, lr.leave_type, lr.comment, lr.status
        FROM leave_requests lr
        JOIN users u ON lr.employee_id = u.id
        WHERE u.manager_id = ?
        ORDER BY lr.date_applied DESC
    ''', (user[0],))
    requests = cur.fetchall()
    conn.close()

    if requests:
        for req in requests:
            leave_id, emp_name, date, ltype, reason, status = req
            st.markdown(f"**Employee:** {emp_name} | **Date:** {date} | **Type:** {ltype}")
            st.markdown(f"**Reason:** {reason}")
            st.markdown(f"**Status:** `{status}`")

            if status == "Waiting":
                col1, col2 = st.columns(2)
                with col1:
                    if st.button(f"✅ Approve", key=f"approve_{leave_id}"):
                        update_leave_status(leave_id, "Approved")
                        st.success("Approved!")
                        st.experimental_rerun()
                with col2:
                    if st.button(f"❌ Reject", key=f"reject_{leave_id}"):
                        update_leave_status(leave_id, "Rejected")
                        st.error("Rejected!")
                        st.experimental_rerun()
            st.markdown("---")
    else:
        st.info("No leave requests yet.")

def update_leave_status(leave_id, new_status):
    conn = create_connection()
    cur = conn.cursor()
    cur.execute("UPDATE leave_requests SET status = ? WHERE id = ?", (new_status, leave_id))
    conn.commit()
    conn.close()
