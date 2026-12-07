
import sqlite3
import streamlit as st
import pandas as pd
import plotly.express as px

# ================================================
# PHASE 9 - PROFESSIONAL UI CONFIGURATION
# ================================================

st.set_page_config(
    page_title="Student Placement Tracker",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

/* SIDEBAR DESIGN */
[data-testid="stSidebar"] {
    background-color: #102A43;
    border-right: 2px solid #243B53;
}

[data-testid="stSidebar"] * {
    color: white;
}

/* METRIC CARDS DESIGN */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #E3F2FD, #FFFFFF);
    border: 1px solid #BBDEFB;
    padding: 22px;
    border-radius: 15px;
    box-shadow: 0 4px 10px rgba(21, 101, 192, 0.10);
    min-height: 115px;
}

[data-testid="stMetricLabel"] {
    color: #1565C0;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #0D47A1;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Student Placement Tracker",
    page_icon="🎓",
    layout="wide"
)

# --------------------------------
# DATABASE INITIALIZATION
# --------------------------------

def create_tables():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            roll_no TEXT,
            email TEXT,
            branch TEXT,
            year TEXT,
            cgpa REAL,
            skills TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS companies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT,
            job_role TEXT,
            required_skills TEXT,
            min_cgpa REAL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT,
            job_role TEXT,
            required_skills TEXT,
            min_cgpa REAL
        )
    """)

    conn.commit()
    conn.close()


create_tables()

# --------------------------------
# DATABASE FUNCTIONS
# --------------------------------

def save_student(name, roll_no, email, branch, year, cgpa, skills):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students
        (name, roll_no, email, branch, year, cgpa, skills)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (name, roll_no, email, branch, year, cgpa, skills))

    conn.commit()
    conn.close()


def add_company(company_name, job_role, required_skills, min_cgpa):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO companies
        (company_name, job_role, required_skills, min_cgpa)
        VALUES (?, ?, ?, ?)
    """, (company_name, job_role, required_skills, min_cgpa))

    conn.commit()
    conn.close()


def add_job(company_name, job_role, required_skills, min_cgpa):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO jobs
        (company_name, job_role, required_skills, min_cgpa)
        VALUES (?, ?, ?, ?)
    """, (company_name, job_role, required_skills, min_cgpa))

    conn.commit()
    conn.close()


def get_students():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()
    return students


def get_companies():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM companies")
    companies = cursor.fetchall()

    conn.close()
    return companies


def get_jobs():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM jobs")
    jobs = cursor.fetchall()

    conn.close()
    return jobs


def update_skills(roll_no, new_skills):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET skills = ?
        WHERE roll_no = ?
    """, (", ".join(new_skills), roll_no))

    conn.commit()
    conn.close()


def update_cgpa(roll_no, cgpa):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET cgpa = ?
        WHERE roll_no = ?
    """, (cgpa, roll_no))

    conn.commit()
    conn.close()


def get_student(roll_no):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM students WHERE roll_no = ?
    """, (roll_no,))

    student = cursor.fetchone()

    conn.close()
    return student


# --------------------------------
# ELIGIBILITY FUNCTIONS
# --------------------------------

def check_eligibility(cgpa, skills, jobs):

    student_skills = [
        skill.strip().lower() for skill in skills
    ]

    for job in jobs:

        min_cgpa = float(job[4])

        required_skills = [
            skill.strip().lower()
            for skill in str(job[3]).split(",")
            if skill.strip()
        ]

        if cgpa >= min_cgpa and all(
            skill in student_skills
            for skill in required_skills
        ):
            return "Eligible"

    return "Not Eligible"


def find_matching_jobs(student):
    student_cgpa = student[6]

    student_skills = set(
        skill.strip().lower()
        for skill in student[7].split(",")
        if skill.strip()
    )

    jobs = get_jobs()
    eligible_jobs = []

    for job in jobs:

        required_skills = set(
            skill.strip().lower()
            for skill in job[3].split(",")
            if skill.strip()
        )

        if (
            student_cgpa >= job[4]
            and required_skills.issubset(student_skills)
        ):
            eligible_jobs.append(job)

    return eligible_jobs



# --------------------------------
# SIDEBAR NAVIGATION
# --------------------------------

st.sidebar.title("🎓 Placement Tracker")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Student Management",
        "Company Management",
        "Job Openings",
        "Placement Eligibility",
        "Skill Gap Analysis"
    ]
)

st.title("🎓 Student Placement and Skill Tracker")

# ================================================
# 1. DASHBOARD
# ================================================

if page == "Dashboard":

    st.markdown("""
<h1 style='text-align: center; color: #1565C0;'>
🎓 Student Placement Dashboard
</h1>
<p style='text-align: center; color: gray;'>
Track Students • Skills • Companies • Job Opportunities
</p>
""", unsafe_allow_html=True)
    
    # ================================================
    # DASHBOARD STATISTICS
    # ================================================

    students = get_students()
    companies = get_companies()
    jobs = get_jobs()

    total_students = len(students)
    total_companies = len(companies)
    total_jobs = len(jobs)

    eligible_count = 0

    for student in students:

        result = check_eligibility(
            float(student[6]),
            str(student[7]).split(","),
            jobs
        )

        if result == "Eligible":
            eligible_count += 1

    st.subheader("📊 Overall Statistics")

    st.markdown("""
<style>
[data-testid="stMetric"] {
    background-color: #F0F7FF;
    border: 1px solid #D6E8FF;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.08);
}
</style>
""", unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "👨‍🎓 Total Students",
        total_students
    )

    col2.metric(
        "🏢 Total Companies",
        total_companies
    )

    col3.metric(
        "💼 Job Openings",
        total_jobs
    )

    col4.metric(
        "✅ Eligible Students",
        eligible_count
    )

    st.divider()


    students = get_students()
    companies = get_companies()
    jobs = get_jobs()

   


    
    # ================================================
    # PHASE 9 - TWO COLUMN DASHBOARD
    # ================================================

    st.divider()

    col1, col2 = st.columns(2)

    # ================================================
    # LEFT COLUMN - MOST DEMANDED SKILLS
    # ================================================

    with col1:

        st.subheader("🔥 Most Demanded Job Skills")

        skill_demand = {}

        for job in jobs:

            required_skills = str(job[3]).split(",")

            for skill in required_skills:

                skill = skill.strip().lower()

                if skill:

                    skill_demand[skill] = (
                        skill_demand.get(skill, 0) + 1
                    )

        if skill_demand:

            df_demand = pd.DataFrame(
                list(skill_demand.items()),
                columns=["Skill", "Job Demand"]
            )

            df_demand = df_demand.sort_values(
                by="Job Demand",
                ascending=False
            )

            fig = px.bar(
                df_demand,
                x="Skill",
                y="Job Demand",
                title="Most Demanded Job Skills",
                color="Job Demand",
                color_continuous_scale="Blues",
                text="Job Demand"
            )

            fig.update_layout(
                plot_bgcolor="white",
                paper_bgcolor="white",
                title_x=0.5,
                xaxis_title="Technical Skills",
                yaxis_title="Number of Job Openings"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info("No job skill requirements available.")

    # ================================================
    # RIGHT COLUMN - COMPANY JOB OPENINGS
    # ================================================

    with col2:

        st.subheader("🏢 Company-wise Job Openings")

        company_openings = {}

        for job in jobs:

            company_name = job[1]

            company_openings[company_name] = (
                company_openings.get(company_name, 0) + 1
            )

        if company_openings:

            df_company = pd.DataFrame(
                list(company_openings.items()),
                columns=["Company", "Job Openings"]
            )

            fig_company = px.bar(
                df_company,
                x="Company",
                y="Job Openings",
                title="Company-wise Job Openings",
                color="Job Openings",
                color_continuous_scale="Blues",
                text="Job Openings"
            )

            fig_company.update_layout(
                plot_bgcolor="white",
                paper_bgcolor="white",
                title_x=0.5,
                xaxis_title="Companies",
                yaxis_title="Number of Job Openings"
            )

            st.plotly_chart(
                fig_company,
                use_container_width=True
            )

        else:

            st.info("No company job openings available.")
    

        # PLACEMENT ELIGIBILITY DISTRIBUTION

    st.divider()
    st.subheader("🎓 Placement Eligibility Distribution")

    eligible_students = 0
    not_eligible_students = 0

    for student in students:

        result = check_eligibility(
            float(student[6]),
            str(student[7]).split(","),
            jobs
        )

        if result == "Eligible":
            eligible_students += 1
        else:
            not_eligible_students += 1

    if students:

        df_eligibility = pd.DataFrame({
            "Status": ["Eligible", "Not Eligible"],
            "Students": [
                eligible_students,
                not_eligible_students
            ]
        })

        fig_eligibility = px.bar(
            df_eligibility,
            x="Status",
            y="Students",
            color="Status",
            text="Students",
            title="Eligible vs Not Eligible Students",
            color_discrete_map={
                "Eligible": "#1565C0",
                "Not Eligible": "#90A4AE"
            }
        )

        fig_eligibility.update_traces(
            textposition="outside"
        )

        fig_eligibility.update_layout(
            height=350,
            showlegend=False,
            yaxis=dict(
                rangemode="tozero",
                dtick=1
            )
        )

        st.plotly_chart(
            fig_eligibility,
            use_container_width=True
        )

    else:
        st.info("No student records available.")
    # ================================================
    # PLACEMENT ELIGIBILITY OVERVIEW
    # ================================================

    st.divider()

    st.subheader("🎯 Placement Eligibility Overview")

    col4, col5 = st.columns(2)

    col4.metric("Eligible Students", eligible_students)
    col5.metric("Not Eligible Students", not_eligible_students)

    if students:

        eligibility_df = pd.DataFrame({
            "Status": ["Eligible", "Not Eligible"],
            "Students": [
                eligible_students,
                not_eligible_students
            ]
        })

        fig = px.pie(
            eligibility_df,
            names="Status",
            values="Students",
            title="Student Placement Eligibility",
            hole=0.55,
            color="Status",
            color_discrete_map={
                "Eligible": "#22C55E",
                "Not Eligible": "#F97316"
            }
        )

        fig.update_traces(
            textinfo="label+percent",
            textposition="inside"
        )

        fig.update_layout(height=420)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("Register students to view eligibility analytics.")

    # ================================================
    # COMPANY JOB OPENINGS
    # ================================================

    st.divider()

    st.subheader("🏢 Job Openings by Company")

    if jobs:

        job_df = pd.DataFrame(
            jobs,
            columns=[
                "ID",
                "Company Name",
                "Job Role",
                "Required Skills",
                "Minimum CGPA"
            ]
        )

        company_counts = (
            job_df["Company Name"]
            .value_counts()
            .reset_index()
        )

        company_counts.columns = [
            "Company",
            "Job Openings"
        ]

        fig = px.bar(
            company_counts,
            x="Company",
            y="Job Openings",
            title="Available Job Openings by Company",
            color="Company",
            text="Job Openings",
            template="plotly_white"
        )

        fig.update_traces(
            textposition="outside"
        )

        fig.update_layout(
            height=450,
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("No job openings available yet.")

    # ================================================
    # POPULAR STUDENT SKILLS
    # ================================================

    st.divider()

    st.subheader("💻 Popular Student Skills")

    skill_list = []

    for student in students:

        skills = str(student[7]).split(",")

        for skill in skills:

            skill = skill.strip()

            if skill:
                skill_list.append(skill.title())

    if skill_list:

        skill_counts = pd.Series(skill_list).value_counts()

        st.bar_chart(skill_counts)

    else:
        st.info("No student skills added yet.")

        # ================================================
    # PHASE 8.1 - SKILL GAP ANALYSIS
    # ================================================

    st.divider()
    st.subheader("📊 Skill Gap Analysis")

    required_skills = ["Python", "SQL", "Java", "HTML", "CSS"]

    if students:
        missing_skills = {}

        for skill in required_skills:
            count = 0

            for student in students:
                student_skills = [
                    s.strip().lower()
                    for s in str(student[7]).split(",")
                ]

                if skill.lower() not in student_skills:
                    count += 1

            missing_skills[skill] = count

        skill_gap_df = pd.DataFrame({
            "Skill": list(missing_skills.keys()),
            "Students Missing": list(missing_skills.values())
        })

        fig_gap = px.bar(
            skill_gap_df,
            x="Skill",
            y="Students Missing",
            title="Skills Students Need to Improve",
            text="Students Missing",
            color="Students Missing",
            color_continuous_scale="Blues"
        )

        fig_gap.update_layout(
            template="plotly_white",
            height=400,
            yaxis=dict(rangemode="tozero", dtick=1)
        )

        fig_gap.update_traces(textposition="outside")

        st.plotly_chart(fig_gap, use_container_width=True)

    else:
        st.info("Register students to view skill gap analysis.")

        # ================================================
    # PHASE 9 - PERSONALIZED SKILL RECOMMENDATIONS
    # ================================================

    st.divider()
    st.subheader("🎯 Personalized Skill Recommendations")

    if students and jobs:

        for student in students:

            student_name = student[1]

            student_skills = [
                s.strip().lower()
                for s in str(student[7]).split(",")
            ]

            recommended_skills = set()

            for job in jobs:

                required_skills = [
                    s.strip().lower()
                    for s in str(job[3]).split(",")
                    if s.strip()
                ]

                for skill in required_skills:

                    if skill not in student_skills:
                        recommended_skills.add(skill)

            with st.expander(f"👨‍🎓 {student_name}"):

                if recommended_skills:

                    st.write("**Skills you can learn:**")

                    st.write(
                        ", ".join(
                            skill.title()
                            for skill in sorted(recommended_skills)
                        )
                    )

                else:
                    st.success("You already have all listed job skills!")

    else:
        st.info("Add students and job openings to get recommendations.")
    # ================================================
    # RECENTLY REGISTERED STUDENTS
    # ================================================

    st.divider()

    st.subheader("👨‍🎓 Recently Registered Students")

    if students:

        df = pd.DataFrame(
            students,
            columns=[
                "ID",
                "Name",
                "Roll Number",
                "Email",
                "Branch",
                "Year",
                "CGPA",
                "Skills"
            ]
        )

        st.dataframe(
            df.tail(5),
            use_container_width=True
        )

    else:
        st.info("No students registered yet.")

    st.divider()

    st.success(
        "Welcome to the Student Placement and Skill Tracker!"
    )


# ================================================
# 2. STUDENT MANAGEMENT
# ================================================

elif page == "Student Management":

    st.header("👨‍🎓 Student Management")

    st.subheader("📝 Student Registration")

    with st.form("student_registration"):

        name = st.text_input("Enter Your Name")

        roll_no = st.text_input("Enter Roll Number")

        email = st.text_input("Enter Email")

        branch = st.selectbox(
            "Select Branch",
            ["CSE", "ECE", "EEE", "IT", "Other"]
        )

        year = st.selectbox(
            "Select Year",
            ["1st Year", "2nd Year", "3rd Year", "4th Year"]
        )

        cgpa = st.number_input(
            "Enter CGPA",
            min_value=0.0,
            max_value=10.0,
            step=0.1
        )

        skills = st.multiselect(
            "Select Programming Skills",
            ["Python", "Java", "C", "C++", "SQL", "HTML", "CSS"]
        )

        submit = st.form_submit_button("Register Student")

        if submit:

            if not name.strip() or not roll_no.strip() or not email.strip():
                st.warning("Please fill all personal details.")

            elif not skills:
                st.warning("Please select at least one skill.")

            elif get_student(roll_no.strip()):
                st.warning("This roll number is already registered.")

            else:
                save_student(
                    name.strip(),
                    roll_no.strip(),
                    email.strip(),
                    branch,
                    year,
                    cgpa,
                    ", ".join(skills)
                )

                st.success("Student registered successfully!")

    # REGISTERED STUDENTS

    st.divider()

    st.subheader("📋 Registered Students")

    students = get_students()

    if students:

        df = pd.DataFrame(
            students,
            columns=[
                "ID",
                "Name",
                "Roll Number",
                "Email",
                "Branch",
                "Year",
                "CGPA",
                "Skills"
            ]
        )

        st.write("Total Registered Students:", len(students))

        st.dataframe(
            df,
            use_container_width=True
        )

    else:
        st.info("No students registered yet.")

    # UPDATE SKILLS

    st.divider()

    st.subheader("🛠️ Update Student Skills")

    if students:

        roll_numbers = [
            student[2] for student in students
        ]

        selected_roll = st.selectbox(
            "Select Student Roll Number",
            roll_numbers,
            key="skill_roll"
        )

        new_skills = st.multiselect(
            "Update Technical Skills",
            ["Python", "Java", "C", "C++", "SQL", "HTML", "CSS"],
            key="new_skills"
        )

        if st.button("Update Skills"):

            update_skills(selected_roll, new_skills)

            st.success("Skills updated successfully!")

    else:
        st.info("Register a student first.")

    # UPDATE CGPA

    st.divider()

    st.subheader("📚 Update Student CGPA")

    if students:

        selected_cgpa_roll = st.selectbox(
            "Select Student",
            [student[2] for student in students],
            key="cgpa_roll"
        )

        new_cgpa = st.number_input(
            "Enter New CGPA",
            min_value=0.0,
            max_value=10.0,
            step=0.1,
            key="new_cgpa"
        )

        if st.button("Update CGPA"):

            update_cgpa(
                selected_cgpa_roll,
                new_cgpa
            )

            st.success("CGPA updated successfully!")

    else:
        st.info("Register a student first.")


# ================================================
# 3. COMPANY MANAGEMENT
# ================================================

elif page == "Company Management":

    st.header("🏢 Company Management")

    st.subheader("Add Company Details")

    with st.form("company_form"):

        company_name = st.text_input("Company Name")

        job_role = st.text_input("Job Role")

        required_skills = st.multiselect(
            "Required Skills",
            ["Python", "Java", "SQL", "C", "C++", "HTML", "CSS"]
        )

        min_cgpa = st.number_input(
            "Minimum CGPA",
            min_value=0.0,
            max_value=10.0,
            step=0.1
        )

        submit_company = st.form_submit_button("Add Company")

        if submit_company:

            if company_name.strip() and job_role.strip() and required_skills:

                add_company(
                    company_name.strip(),
                    job_role.strip(),
                    ", ".join(required_skills),
                    min_cgpa
                )

                st.success("Company details added successfully!")

            else:
                st.warning("Please fill all company details.")

    # AVAILABLE COMPANIES
    
    st.divider()

    st.subheader("📋 Available Companies")

    companies = get_companies()

    if companies:

        df = pd.DataFrame(
            companies,
            columns=[
                "ID",
                "Company Name",
                "Job Role",
                "Required Skills",
                "Minimum CGPA"
            ]
        )

        st.write("Total Companies:", len(companies))

        st.dataframe(
            df,
            use_container_width=True
        )

    else:
        st.info("No companies added yet.")


# ================================================
# 4. JOB OPENINGS
# ================================================

elif page == "Job Openings":

    st.header("💼 Job Openings")

    st.subheader("Add Job Opening")

    companies = get_companies()

    company_names = list(dict.fromkeys(
        company[1] for company in companies
    ))

    if company_names:

        with st.form("job_form"):

            company_name = st.selectbox(
                "Select Company",
                company_names
            )

            job_role = st.text_input("Job Role")

            required_skills = st.text_input(
                "Required Skills (Example: Python, SQL)"
            )

            min_cgpa = st.number_input(
                "Minimum CGPA",
                min_value=0.0,
                max_value=10.0,
                step=0.1
            )

            submit_job = st.form_submit_button("Add Job")

            if submit_job:

                if job_role.strip() and required_skills.strip():

                    add_job(
                        company_name,
                        job_role.strip(),
                        required_skills.strip(),
                        min_cgpa
                    )

                    st.success("Job opening added successfully!")

                else:
                    st.warning("Please fill all job details.")

    else:
        st.warning("Please add a company first.")

    # AVAILABLE JOB OPENINGS

    st.divider()

    st.subheader("📋 Available Job Openings")

    jobs = get_jobs()

    if jobs:

        df_jobs = pd.DataFrame(
            jobs,
            columns=[
                "ID",
                "Company Name",
                "Job Role",
                "Required Skills",
                "Minimum CGPA"
            ]
        )

        st.write("Total Job Openings:", len(jobs))

        st.dataframe(
            df_jobs,
            use_container_width=True
        )

    else:
        st.info("No job openings available yet.")



# ================================================
# 5. PLACEMENT ELIGIBILITY
# ================================================

elif page == "Placement Eligibility":

    st.header("🎯 Placement Eligibility")

    st.write(
        "Check whether a student meets the placement requirements "
        "and find matching job opportunities."
    )

    st.divider()

    students = get_students()

    if students:

        roll_no = st.selectbox(
            "Select Student Roll Number",
            [student[2] for student in students],
            key="placement_roll"
        )

        if st.button("Check Eligibility"):

            student = get_student(roll_no)

            if student:

                student_cgpa = student[6]
                student_skills = student[7].split(",")

                st.subheader("Student Details")

                col1, col2 = st.columns(2)

                col1.metric("CGPA", student_cgpa)

                col2.write("**Technical Skills:**")
                col2.write(student[7])

                jobs = get_jobs()

                jobs = get_jobs()

                result = check_eligibility(


                     student_cgpa,
                    student_skills,
                    jobs
                )

                if result == "Eligible":

                    st.success(
                        "Congratulations! You are Eligible!"
                    )

                else:

                    st.warning(
                        "Sorry! You are Not Eligible."
                    )

                    

                # =================================
                # MATCHING JOBS
                # =================================

                st.divider()

                st.subheader("🔍 Find Matching Jobs")

                eligible_jobs = find_matching_jobs(student)

                if eligible_jobs:

                    st.success(
                        f"You are eligible for {len(eligible_jobs)} job opening(s)!"
                    )

                    df_jobs = pd.DataFrame(
                        eligible_jobs,
                        columns=[
                            "ID",
                            "Company",
                            "Job Role",
                            "Required Skills",
                            "Minimum CGPA"
                        ]
                    )

                    st.dataframe(
                        df_jobs,
                        use_container_width=True
                    )

                else:

                    st.warning(
                        "No matching job openings found."
                    )

    else:

        st.info("Please register a student first.")

    st.divider()

    st.subheader("📌 Placement Requirements")

    st.write("""
        - Eligibility is based on individual job requirements.
        - Each company can specify its own minimum CGPA.
        - Each job can have different required technical skills.
        - Students are matched based on CGPA and skills.
    """)


# ================================================
# 6. SKILL GAP ANALYSIS
# ================================================

elif page == "Skill Gap Analysis":

    st.header("💻 Skill Gap Analysis")

    st.write(
        "Identify the skills students have and the skills "
        "they need to learn for available job opportunities."
    )

    st.divider()

    students = get_students()
    jobs = get_jobs()

    if students and jobs:

        roll_no = st.selectbox(
            "Select Student Roll Number",
            [student[2] for student in students],
            key="skill_gap_roll"
        )

        student = get_student(roll_no)

        if student:

            student_skills = [
                skill.strip().lower()
                for skill in str(student[7]).split(",")
                if skill.strip()
            ]

            st.subheader("👨‍🎓 Student Details")

            st.write("**Student Name:**", student[1])
            st.write("**Roll Number:**", student[2])
            st.write("**Current Skills:**", student[7])

            st.divider()

            st.subheader("🎯 Select Job Role")

            job_options = [
                f"{job[1]} - {job[2]}"
                for job in jobs
            ]

            selected_job = st.selectbox(
                "Choose Company and Job Role",
                job_options,
                key="skill_gap_job"
            )

            selected_index = job_options.index(selected_job)
            selected_job_data = jobs[selected_index]

            required_skills = [
                skill.strip().lower()
                for skill in str(selected_job_data[3]).split(",")
                if skill.strip()
            ]

            matched_skills = [
                skill for skill in required_skills
                if skill in student_skills
            ]

            missing_skills = [
                skill for skill in required_skills
                if skill not in student_skills
            ]

            total_skills = len(required_skills)

            match_percentage = (
                len(matched_skills) / total_skills * 100
                if total_skills > 0 else 0
            )

            st.divider()

            st.subheader("📊 Skill Analysis")

            col1, col2, col3 = st.columns(3)

            col1.metric("Required Skills", total_skills)
            col2.metric("Matched Skills", len(matched_skills))

            col3.metric(
                "Skill Match",
                f"{match_percentage:.1f}%"
            )

            st.progress(match_percentage / 100)

            st.divider()

            st.subheader("✅ Skills You Have")

            if matched_skills:

                st.success(
                    ", ".join(matched_skills).title()
                )

            else:

                st.info("No matching skills found.")

            st.subheader("📚 Skills You Need to Learn")

            if missing_skills:

                st.warning(
                    ", ".join(missing_skills).title()
                )

            else:

                st.success(
                    "Congratulations! You have all required skills."
                )

    elif not students:

        st.info(
            "Register students to use Skill Gap Analysis."
        )

    else:

        st.info(
            "Add job openings to use Skill Gap Analysis."
        )
