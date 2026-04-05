import streamlit as st
import sqlite3
from datetime import date

st.set_page_config(page_title="Blood Donation System", layout="wide")
st.title("🩸 Blood Donation Management System")
st.markdown("### DBMS Mini Project - Karan")

# Database Connection
conn = sqlite3.connect('blood_donation.db', check_same_thread=False)
cursor = conn.cursor()

# Sidebar Menu
menu = st.sidebar.selectbox(
    "Select Operation",
    ["🏠 Home", "➕ Add Patient", "➕ Add Donor", "➕ Add Blood Bank", 
     "📝 Record Donation", "📋 View All Records", "🔍 Search by Blood Group",
     "✏️ Update / Delete"]
)

# ====================== HOME ======================
if menu == "🏠 Home":
    st.success("✅ Database connected successfully using sqlite3!")
    st.write("**Features Demonstrated:**")
    st.write("- Full CRUD operations with real database connectivity")
    st.write("- 3NF Normalized Schema")
    st.write("- ER Diagram, SQL Queries, and simple UI")
    st.info("This is a simple yet complete DBMS project.")

# ====================== ADD PATIENT ======================
elif menu == "➕ Add Patient":
    st.subheader("Add New Patient")
    col1, col2 = st.columns(2)
    with col1:
        pid = st.text_input("Patient ID (e.g. P001)")
        name = st.text_input("Patient Name")
    with col2:
        bg = st.selectbox("Blood Group", ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"])
        disease = st.text_input("Disease / Condition (optional)")
    
    if st.button("Add Patient"):
        if pid and name:
            try:
                cursor.execute("INSERT INTO Patient VALUES (?, ?, ?, ?)", 
                             (pid, name, bg, disease))
                conn.commit()
                st.success(f"Patient {name} added successfully!")
            except Exception as e:
                st.error(f"Error: {e}")
        else:
            st.warning("Patient ID and Name are required")

# ====================== ADD DONOR ======================
elif menu == "➕ Add Donor":
    st.subheader("Add New Donor")
    col1, col2 = st.columns(2)
    with col1:
        did = st.text_input("Donor ID (e.g. D001)")
        name = st.text_input("Donor Name")
        bg = st.selectbox("Blood Group", ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"])
    with col2:
        address = st.text_input("Address")
        contact = st.text_input("Contact Number")
        report = st.text_area("Medical Report / Notes (optional)", height=100)
    
    if st.button("Add Donor"):
        if did and name:
            try:
                cursor.execute("INSERT INTO Donor VALUES (?, ?, ?, ?, ?, ?)", 
                             (did, name, bg, report, address, contact))
                conn.commit()
                st.success(f"Donor {name} added successfully!")
            except Exception as e:
                st.error(f"Error: {e}")
        else:
            st.warning("Donor ID and Name are required")

# ====================== ADD BLOOD BANK ======================
elif menu == "➕ Add Blood Bank":
    st.subheader("Add New Blood Bank")
    name = st.text_input("Blood Bank Name")
    address = st.text_input("Address")
    contact = st.text_input("Contact Number")
    
    if st.button("Add Blood Bank"):
        if name:
            try:
                cursor.execute("INSERT INTO Blood_Bank VALUES (?, ?, ?)", 
                             (name, address, contact))
                conn.commit()
                st.success(f"Blood Bank {name} added successfully!")
            except Exception as e:
                st.error(f"Error: {e}")
        else:
            st.warning("Blood Bank Name is required")

# ====================== RECORD DONATION ======================
elif menu == "📝 Record Donation":
    st.subheader("Record a New Donation")
    col1, col2 = st.columns(2)
    
    with col1:
        cursor.execute("SELECT Donor_Id, Donor_Name FROM Donor")
        donors = cursor.fetchall()
        donor_options = [f"{d[0]} - {d[1]}" for d in donors] if donors else []
        selected_donor = st.selectbox("Select Donor", donor_options) if donor_options else None
        
        cursor.execute("SELECT Bank_Name FROM Blood_Bank")
        banks = [b[0] for b in cursor.fetchall()]
        selected_bank = st.selectbox("Select Blood Bank", banks) if banks else None
    
    with col2:
        cursor.execute("SELECT Patient_Id, Patient_Name FROM Patient")
        patients = cursor.fetchall()
        patient_options = ["None (Stock only)"] + [f"{p[0]} - {p[1]}" for p in patients]
        selected_patient = st.selectbox("Select Patient (optional)", patient_options)
        
        donation_date = st.date_input("Donation Date", value=date.today())
    
    if st.button("Record Donation"):
        if selected_donor and selected_bank:
            donor_id = selected_donor.split(" - ")[0]
            patient_id = selected_patient.split(" - ")[0] if selected_patient != "None (Stock only)" else None
            
            try:
                cursor.execute("""
                    INSERT INTO Donation (Donor_Id, Bank_Name, Patient_Id, Donation_Date)
                    VALUES (?, ?, ?, ?)
                """, (donor_id, selected_bank, patient_id, donation_date))
                conn.commit()
                st.success("Donation recorded successfully!")
            except Exception as e:
                st.error(f"Error: {e}")
        else:
            st.warning("Please select Donor and Blood Bank")

# ====================== VIEW ALL RECORDS ======================
elif menu == "📋 View All Records":
    st.subheader("All Database Records")
    tab1, tab2, tab3, tab4 = st.tabs(["Patients", "Donors", "Blood Banks", "Donations"])
    
    with tab1:
        cursor.execute("SELECT * FROM Patient")
        st.dataframe(cursor.fetchall(), use_container_width=True)
    
    with tab2:
        cursor.execute("SELECT * FROM Donor")
        st.dataframe(cursor.fetchall(), use_container_width=True)
    
    with tab3:
        cursor.execute("SELECT * FROM Blood_Bank")
        st.dataframe(cursor.fetchall(), use_container_width=True)
    
    with tab4:
        cursor.execute("SELECT * FROM Donation")
        st.dataframe(cursor.fetchall(), use_container_width=True)

# ====================== SEARCH BY BLOOD GROUP ======================
elif menu == "🔍 Search by Blood Group":
    st.subheader("Search Compatible Donors")
    bg = st.selectbox("Blood Group", ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"])
    
    if st.button("Find Donors"):
        cursor.execute("SELECT * FROM Donor WHERE Blood_Group = ?", (bg,))
        results = cursor.fetchall()
        if results:
            st.dataframe(results, use_container_width=True)
            st.success(f"Found {len(results)} donor(s) with {bg} blood group")
        else:
            st.info("No donors found for this blood group")

# ====================== UPDATE / DELETE ======================
elif menu == "✏️ Update / Delete":
    st.subheader("Delete Records (Simple)")
    table = st.selectbox("Select Table", ["Patient", "Donor", "Blood_Bank"])
    
    record_id = st.text_input(f"Enter {table} ID to Delete")
    if st.button(f"Delete from {table}"):
        try:
            if table == "Patient":
                cursor.execute("DELETE FROM Patient WHERE Patient_Id = ?", (record_id,))
            elif table == "Donor":
                cursor.execute("DELETE FROM Donor WHERE Donor_Id = ?", (record_id,))
            elif table == "Blood_Bank":
                cursor.execute("DELETE FROM Blood_Bank WHERE Bank_Name = ?", (record_id,))
            conn.commit()
            st.success("Record deleted successfully!")
        except Exception as e:
            st.error(f"Error: {e}")

# Sample SQL Queries (for your report)
if st.sidebar.checkbox("Show Sample SQL Queries for Report"):
    st.sidebar.code("""
-- Find donors for a specific patient
SELECT d.* FROM Donor d 
WHERE d.Blood_Group = (SELECT Blood_Group FROM Patient WHERE Patient_Id = 'P001');

-- Count donations per blood bank
SELECT Bank_Name, COUNT(*) as Total_Donations 
FROM Donation GROUP BY Bank_Name;
    """, language="sql")

st.sidebar.caption("Built with Python + SQLite + Streamlit")