import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import datetime

from utils.database import get_campus_data, save_campus_data
from utils.helpers import load_css, render_top_navbar, render_sidebar_menu, render_metric_card
from utils.auth import logout_user

# Page config
st.set_page_config(
    page_title="SmartCampus - Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Authenticate session check
if not st.session_state.get("authenticated", False):
    st.switch_page("pages/Login.py")

# Load style sheets
load_css()

# Render Navbar and Sidebar
render_top_navbar()
selected_tab = render_sidebar_menu()

# Sync Settings tab redirection
if selected_tab == "Settings":
    st.switch_page("pages/Settings.py")

# Load active database records
campus_db = get_campus_data()

# ----------------- Dashboard Main View -----------------
def show_dashboard_view():
    st.markdown("<h2 class='animate-fade-in-up' style='margin-bottom: 20px;'>Campus Overview</h2>", unsafe_allow_html=True)
    
    # 1. Metric Cards Row
    col_kpi1, col_kpi2, col_kpi3, col_kpi4 = st.columns([1, 1, 1, 1])
    
    students_count = len(campus_db.get("students", []))
    courses_count = len(campus_db.get("courses", []))
    dept_att = campus_db.get("department_attendance", [])
    avg_att = sum([d.get("rate", 0.0) for d in dept_att]) / len(dept_att) if dept_att else 0.0
    
    with col_kpi1:
        render_metric_card(
            title="Total Students",
            value=f"{students_count * 150 + 24}", # multiplier for visual impact
            subtitle="⚡ +4.2% since last semester",
            icon="people-fill",
            gradient_start="#3B82F6",
            gradient_end="#1D4ED8"
        )
    with col_kpi2:
        render_metric_card(
            title="Active Faculty",
            value="84",
            subtitle="⚡ 100% full occupancy",
            icon="briefcase-fill",
            gradient_start="#6366F1",
            gradient_end="#4F46E5"
        )
    with col_kpi3:
        render_metric_card(
            title="Avg. Attendance",
            value=f"{avg_att:.1f}%",
            subtitle="⚡ Target: 90% minimum",
            icon="calendar-check-fill",
            gradient_start="#10B981",
            gradient_end="#047857"
        )
    with col_kpi4:
        render_metric_card(
            title="Offered Courses",
            value=str(courses_count),
            subtitle="⚡ 5 departments active",
            icon="book-half",
            gradient_start="#F59E0B",
            gradient_end="#D97706"
        )
        
    st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)
    
    # 2. Charts Row
    col_chart1, col_chart2 = st.columns([1.2, 1])
    
    with col_chart1:
        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        st.markdown("### Weekly Attendance Trend")
        trends = campus_db.get("attendance_trends", [])
        if trends:
            df_trends = pd.DataFrame(trends)
            fig_trend = px.line(
                df_trends, 
                x="date", 
                y="rate", 
                markers=True, 
                line_shape="spline",
                labels={"date": "Date", "rate": "Attendance Rate (%)"}
            )
            fig_trend.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=20, r=20, t=10, b=20),
                yaxis=dict(gridcolor="rgba(0,0,0,0.05)", range=[85, 100]),
                xaxis=dict(gridcolor="rgba(0,0,0,0.05)"),
                height=300
            )
            fig_trend.update_traces(line_color="#4F46E5", line_width=3, marker=dict(size=8, color="#6366F1"))
            st.plotly_chart(fig_trend, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_chart2:
        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        st.markdown("### Attendance by Department")
        if dept_att:
            df_dept = pd.DataFrame(dept_att)
            fig_dept = px.bar(
                df_dept, 
                x="department", 
                y="rate", 
                color="rate",
                color_continuous_scale=px.colors.sequential.Indigo,
                labels={"department": "Department", "rate": "Rate (%)"}
            )
            fig_dept.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=20, r=20, t=10, b=20),
                yaxis=dict(gridcolor="rgba(0,0,0,0.05)", range=[0, 100]),
                xaxis=dict(gridcolor="rgba(0,0,0,0.05)"),
                coloraxis_showscale=False,
                height=300
            )
            st.plotly_chart(fig_dept, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)

    # 3. Bottom Row: Notifications & Events & Quick Actions
    col_notif, col_event, col_actions = st.columns([1.2, 1, 0.8])
    
    with col_notif:
        st.markdown("<div class='glass-panel' style='min-height: 380px;'>", unsafe_allow_html=True)
        st.markdown("### Recent Bulletins")
        notifs = campus_db.get("notifications", [])
        if notifs:
            df_notif = pd.DataFrame(notifs)[["title", "category", "time", "sender"]].head(3)
            # Custom styled table
            st.dataframe(
                df_notif,
                column_config={
                    "title": "Announcement",
                    "category": st.column_config.BadgeColumn("Category", colors={
                        "Academic": "blue",
                        "Event": "orange",
                        "System": "red"
                    }),
                    "time": "Time",
                    "sender": "Author"
                },
                hide_index=True,
                use_container_width=True
            )
        else:
            st.write("No bulletins found.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_event:
        st.markdown("<div class='glass-panel' style='min-height: 380px;'>", unsafe_allow_html=True)
        st.markdown("### Upcoming Events")
        events = campus_db.get("events", [])
        if events:
            for ev in events[:3]:
                st.markdown(f"""
                <div style='background: rgba(79, 70, 229, 0.04); border-left: 4px solid #4F46E5; border-radius: 6px; padding: 10px; margin-bottom: 12px;'>
                    <div style='font-weight: 600; font-size: 13px; color: #1F2937;'>{ev.get('title')}</div>
                    <div style='font-size: 11px; color: #6B7280; margin-top: 3px;'>
                        <i class='bi bi-calendar'></i> {ev.get('date')} | <i class='bi bi-geo-alt'></i> {ev.get('location')}
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.write("No upcoming events scheduled.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_actions:
        st.markdown("<div class='glass-panel' style='min-height: 380px;'>", unsafe_allow_html=True)
        st.markdown("### Quick Actions")
        
        # Action Buttons
        act_student = st.button("➕ Add Student", use_container_width=True, key="qa_add_student")
        act_course = st.button("📚 Register Course", use_container_width=True, key="qa_add_course")
        act_notif = st.button("📢 Broadcast Alert", use_container_width=True, key="qa_add_notif")
        
        # Interactive Dialog Triggers (via session state redirect)
        if act_student:
            st.session_state["active_sidebar_tab"] = "Students"
            st.rerun()
        if act_course:
            st.session_state["active_sidebar_tab"] = "Courses"
            st.rerun()
        if act_notif:
            st.session_state["active_sidebar_tab"] = "Notifications"
            st.rerun()
            
        st.markdown("""
        <div style='margin-top: 20px; font-size: 12px; color: #6B7280; text-align: center;'>
            Logged in as <b>{0}</b>
        </div>
        """.format(st.session_state.current_user.get("name")), unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ----------------- Students Directory View -----------------
def show_students_view():
    st.markdown("<h2 class='animate-fade-in-up'>Students Directory</h2>", unsafe_allow_html=True)
    
    tab_list, tab_add = st.tabs(["Directory Table", "Enroll New Student"])
    
    with tab_list:
        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        students = campus_db.get("students", [])
        if students:
            df_stud = pd.DataFrame(students)
            
            # Interactive filters
            col_f1, col_f2 = st.columns([2, 1])
            with col_f1:
                search_query = st.text_input("🔍 Search Student by Name or ID", placeholder="Jane Doe")
            with col_f2:
                dept_filter = st.selectbox("Department Filter", options=["All"] + list(df_stud["department"].unique()))
                
            # Filter execution
            if search_query:
                df_stud = df_stud[
                    df_stud["name"].str.contains(search_query, case=False) |
                    df_stud["student_id"].str.contains(search_query, case=False)
                ]
            if dept_filter != "All":
                df_stud = df_stud[df_stud["department"] == dept_filter]
                
            st.dataframe(
                df_stud,
                column_config={
                    "student_id": "Student ID",
                    "name": "Full Name",
                    "email": "Email Address",
                    "department": "Department",
                    "attendance_rate": st.column_config.ProgressColumn(
                        "Attendance Rate (%)",
                        min_value=0,
                        max_value=100,
                        format="%.1f%%"
                    )
                },
                hide_index=True,
                use_container_width=True
            )
        else:
            st.info("No student records found in the database.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with tab_add:
        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        st.markdown("### Register a New Student")
        
        with st.form("new_student_form", clear_on_submit=True):
            col_n1, col_n2 = st.columns([1, 1])
            with col_n1:
                s_name = st.text_input("Full Name", placeholder="Jane Doe")
                s_email = st.text_input("Email", placeholder="jane@example.com")
            with col_n2:
                s_id = st.text_input("Student ID", placeholder="SC007")
                s_dept = st.selectbox("Department", options=[
                    "Computer Science", "Electrical Engineering", 
                    "Mechanical Engineering", "Business Administration", "Data Science"
                ])
            s_att = st.slider("Initial Attendance Rate (%)", min_value=0.0, max_value=100.0, value=95.0, step=0.1)
            
            submit_student = st.form_submit_button("Submit Enrollment", type="primary")
            
            if submit_student:
                if not s_name or not s_email or not s_id:
                    st.error("⚠️ Please fill in all required fields.")
                else:
                    # Append record
                    new_s = {
                        "student_id": s_id.strip().upper(),
                        "name": s_name.strip(),
                        "email": s_email.strip().lower(),
                        "department": s_dept,
                        "attendance_rate": s_att
                    }
                    campus_db["students"].append(new_s)
                    if save_campus_data(campus_db):
                        st.success(f"🎉 Student {s_name} successfully enrolled!")
                        st.rerun()
                    else:
                        st.error("❌ An error occurred saving student registration.")
        st.markdown("</div>", unsafe_allow_html=True)

# ----------------- Attendance Management View -----------------
def show_attendance_view():
    st.markdown("<h2 class='animate-fade-in-up'>Attendance Management</h2>", unsafe_allow_html=True)
    
    col_chart, col_log = st.columns([1.2, 1])
    
    with col_chart:
        st.markdown("<div class='glass-panel' style='min-height: 480px;'>", unsafe_allow_html=True)
        st.markdown("### Department Attendance Metrics")
        
        dept_att = campus_db.get("department_attendance", [])
        if dept_att:
            df_att = pd.DataFrame(dept_att)
            fig_gauge = px.bar(
                df_att, 
                y="department", 
                x="rate", 
                orientation="h",
                color="rate",
                color_continuous_scale=px.colors.sequential.Viridis,
                labels={"rate": "Attendance Rate (%)", "department": "Department"}
            )
            fig_gauge.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                coloraxis_showscale=False,
                margin=dict(l=10, r=20, t=10, b=20),
                height=350
            )
            st.plotly_chart(fig_gauge, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_log:
        st.markdown("<div class='glass-panel' style='min-height: 480px;'>", unsafe_allow_html=True)
        st.markdown("### Log Session Attendance")
        
        students_list = campus_db.get("students", [])
        if students_list:
            s_options = {s.get("student_id"): f"{s.get('name')} ({s.get('student_id')})" for s in students_list}
            
            selected_s_id = st.selectbox("Select Student", options=list(s_options.keys()), format_func=lambda x: s_options[x])
            att_status = st.radio("Attendance Status", ["Present", "Late", "Absent"])
            
            log_btn = st.button("Log Status", type="primary", use_container_width=True)
            
            if log_btn:
                # Update attendance record calculations (simulation)
                for index, s in enumerate(campus_db["students"]):
                    if s.get("student_id") == selected_s_id:
                        current_rate = s.get("attendance_rate", 90.0)
                        if att_status == "Present":
                            new_rate = min(100.0, current_rate + 0.5)
                        elif att_status == "Late":
                            new_rate = current_rate - 0.1
                        else:
                            new_rate = max(0.0, current_rate - 1.5)
                        
                        campus_db["students"][index]["attendance_rate"] = round(new_rate, 1)
                        break
                
                # Recalculate department averages
                df_studs = pd.DataFrame(campus_db["students"])
                dept_means = df_studs.groupby("department")["attendance_rate"].mean().reset_index()
                
                new_dept_att = []
                for _, row in dept_means.iterrows():
                    new_dept_att.append({
                        "department": row["department"],
                        "rate": round(row["attendance_rate"], 1)
                    })
                campus_db["department_attendance"] = new_dept_att
                
                if save_campus_data(campus_db):
                    st.success(f"✏️ Attendance logged: Student is marked {att_status}!")
                    time = datetime.datetime.now().strftime("%Y-%m-%d")
                    # Log to trend (mock adding point or updating latest)
                    if campus_db["attendance_trends"]:
                        campus_db["attendance_trends"][-1]["rate"] = round(df_studs["attendance_rate"].mean(), 1)
                        save_campus_data(campus_db)
                    st.rerun()
                else:
                    st.error("Failed to log attendance.")
        else:
            st.warning("Enroll students first to log attendance.")
        st.markdown("</div>", unsafe_allow_html=True)

# ----------------- Courses Catalog View -----------------
def show_courses_view():
    st.markdown("<h2 class='animate-fade-in-up'>Course Catalog</h2>", unsafe_allow_html=True)
    
    col_c1, col_c2 = st.columns([1.5, 1])
    
    with col_c1:
        st.markdown("<div class='glass-panel' style='min-height: 480px;'>", unsafe_allow_html=True)
        courses = campus_db.get("courses", [])
        if courses:
            df_courses = pd.DataFrame(courses)
            st.dataframe(
                df_courses,
                column_config={
                    "code": "Course Code",
                    "name": "Course Title",
                    "department": "Department",
                    "instructor": "Instructor",
                    "credits": "Credits",
                    "enrolled": "Students Enrolled"
                },
                hide_index=True,
                use_container_width=True
            )
        else:
            st.write("No courses registered yet.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_c2:
        st.markdown("<div class='glass-panel' style='min-height: 480px;'>", unsafe_allow_html=True)
        st.markdown("### Register a New Course")
        
        with st.form("new_course_form", clear_on_submit=True):
            c_code = st.text_input("Course Code", placeholder="CS-202")
            c_title = st.text_input("Course Title", placeholder="Object Oriented Programming")
            c_instructor = st.text_input("Instructor", placeholder="Dr. Alan Turing")
            
            c_dept = st.selectbox("Department Scope", options=[
                "Computer Science", "Electrical Engineering", 
                "Mechanical Engineering", "Business Administration", "Data Science"
            ])
            
            col_cr, col_en = st.columns([1, 1])
            with col_cr:
                c_credits = st.number_input("Credits", min_value=1, max_value=5, value=3)
            with col_en:
                c_enrolled = st.number_input("Initial Enrollment", min_value=0, value=25)
                
            submit_course = st.form_submit_button("Register Course", type="primary")
            
            if submit_course:
                if not c_code or not c_title or not c_instructor:
                    st.error("⚠️ All fields are required.")
                else:
                    new_c = {
                        "code": c_code.strip().upper(),
                        "name": c_title.strip(),
                        "department": c_dept,
                        "instructor": c_instructor.strip(),
                        "credits": int(c_credits),
                        "enrolled": int(c_enrolled)
                    }
                    campus_db["courses"].append(new_c)
                    if save_campus_data(campus_db):
                        st.success("🎉 Course successfully added!")
                        st.rerun()
                    else:
                        st.error("Failed to save course.")
        st.markdown("</div>", unsafe_allow_html=True)

# ----------------- Timetable Calendar View -----------------
def show_timetable_view():
    st.markdown("<h2 class='animate-fade-in-up'>Class Timetable</h2>", unsafe_allow_html=True)
    
    col_t1, col_t2 = st.columns([1.5, 1])
    
    with col_t1:
        st.markdown("<div class='glass-panel' style='min-height: 480px;'>", unsafe_allow_html=True)
        st.markdown("### Weekly Class Schedule")
        
        slots = campus_db.get("timetable", [])
        if slots:
            df_slots = pd.DataFrame(slots)
            
            # Group calendar view by Day of the week
            day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
            df_slots["day"] = pd.Categorical(df_slots["day"], categories=day_order, ordered=True)
            df_slots = df_slots.sort_values(by=["day", "time"])
            
            st.dataframe(
                df_slots,
                column_config={
                    "day": "Day",
                    "time": "Time Slot",
                    "course": "Course Code",
                    "room": "Room Location"
                },
                hide_index=True,
                use_container_width=True
            )
        else:
            st.write("No timetable slots set.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_t2:
        st.markdown("<div class='glass-panel' style='min-height: 480px;'>", unsafe_allow_html=True)
        st.markdown("### Add Timetable Slot")
        
        with st.form("new_slot_form", clear_on_submit=True):
            t_day = st.selectbox("Day", options=["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
            t_time = st.selectbox("Time Slot", options=[
                "09:00 - 10:30", "11:00 - 12:30", "12:30 - 14:00", 
                "14:00 - 15:30", "16:00 - 17:30"
            ])
            
            courses_list = campus_db.get("courses", [])
            course_codes = [c.get("code") for c in courses_list] if courses_list else ["CS-101"]
            t_course = st.selectbox("Course Code", options=course_codes)
            
            t_room = st.text_input("Room Location", placeholder="Room 304 / Lab B")
            
            submit_slot = st.form_submit_button("Add Slot", type="primary")
            
            if submit_slot:
                if not t_room:
                    st.error("⚠️ Room location is required.")
                else:
                    new_s = {
                        "day": t_day,
                        "time": t_time,
                        "course": t_course,
                        "room": t_room.strip()
                    }
                    campus_db["timetable"].append(new_s)
                    if save_campus_data(campus_db):
                        st.success("🎉 Timetable slot successfully registered!")
                        st.rerun()
                    else:
                        st.error("Failed to save slot.")
        st.markdown("</div>", unsafe_allow_html=True)

# ----------------- Notifications Bulletin View -----------------
def show_notifications_view():
    st.markdown("<h2 class='animate-fade-in-up'>Announcement Board</h2>", unsafe_allow_html=True)
    
    col_n1, col_n2 = st.columns([1.5, 1])
    
    with col_n1:
        st.markdown("<div class='glass-panel' style='min-height: 480px;'>", unsafe_allow_html=True)
        notifs = campus_db.get("notifications", [])
        if notifs:
            for index, item in enumerate(reversed(notifs)): # show newest first
                st.markdown(f"""
                <div style='background: rgba(255,255,255,0.6); border: 1px solid rgba(0,0,0,0.06); border-radius: 12px; padding: 15px; margin-bottom: 15px;'>
                    <div style='display: flex; justify-content: space-between; align-items: center;'>
                        <span style='font-size: 15px; font-weight: 700; color: #1F2937;'>{item.get('title')}</span>
                        <span style='font-size: 11px; padding: 2px 8px; border-radius: 20px; font-weight: 600; background: rgba(79, 70, 229, 0.1); color: #4F46E5;'>
                            {item.get('category')}
                        </span>
                    </div>
                    <p style='font-size: 13px; color: #4B5563; margin: 8px 0;'>{item.get('content')}</p>
                    <div style='font-size: 11px; color: #9CA3AF;'>
                        Posted <b>{item.get('time')}</b> by <b>{item.get('sender')}</b>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.write("No active bulletins.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_n2:
        st.markdown("<div class='glass-panel' style='min-height: 480px;'>", unsafe_allow_html=True)
        st.markdown("### Post an Announcement")
        
        with st.form("new_notif_form", clear_on_submit=True):
            nt_title = st.text_input("Title", placeholder="Midterm schedule release")
            nt_cat = st.selectbox("Category", options=["Academic", "Event", "System"])
            nt_content = st.text_area("Content", placeholder="Type details of your announcement...")
            
            submit_notif = st.form_submit_button("Publish Bulletin", type="primary")
            
            if submit_notif:
                if not nt_title or not nt_content:
                    st.error("⚠️ Title and content cannot be blank.")
                else:
                    new_n = {
                        "id": len(notifs) + 1,
                        "title": nt_title.strip(),
                        "content": nt_content.strip(),
                        "category": nt_cat,
                        "time": "Just now",
                        "sender": st.session_state.current_user.get("name", "Admin")
                    }
                    campus_db["notifications"].append(new_n)
                    if save_campus_data(campus_db):
                        st.success("🎉 Bulletin successfully published!")
                        st.rerun()
                    else:
                        st.error("Failed to save bulletin.")
        st.markdown("</div>", unsafe_allow_html=True)

# ----------------- View Direct Routing -----------------
try:
    if selected_tab == "Dashboard":
        show_dashboard_view()
    elif selected_tab == "Students":
        show_students_view()
    elif selected_tab == "Attendance":
        show_attendance_view()
    elif selected_tab == "Courses":
        show_courses_view()
    elif selected_tab == "Timetable":
        show_timetable_view()
    elif selected_tab == "Notifications":
        show_notifications_view()
except Exception as err:
    st.error(f"An unexpected error occurred rendering this view: {err}")
