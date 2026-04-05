import sqlite3

def init_db():
    conn = sqlite3.connect('blood_donation.db')
    cursor = conn.cursor()

    # Create tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Patient (
            Patient_Id TEXT PRIMARY KEY,
            Patient_Name TEXT NOT NULL,
            Blood_Group TEXT NOT NULL,
            Disease TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Donor (
            Donor_Id TEXT PRIMARY KEY,
            Donor_Name TEXT NOT NULL,
            Blood_Group TEXT NOT NULL,
            Medical_Report TEXT,
            Address TEXT,
            Contact_Number TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Blood_Bank (
            Bank_Name TEXT PRIMARY KEY,
            Address TEXT NOT NULL,
            Contact_Number TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Donation (
            Donation_Id INTEGER PRIMARY KEY AUTOINCREMENT,
            Donor_Id TEXT,
            Bank_Name TEXT,
            Patient_Id TEXT,
            Donation_Date DATE,
            FOREIGN KEY (Donor_Id) REFERENCES Donor(Donor_Id),
            FOREIGN KEY (Bank_Name) REFERENCES Blood_Bank(Bank_Name),
            FOREIGN KEY (Patient_Id) REFERENCES Patient(Patient_Id)
        )
    ''')

    conn.commit()
    conn.close()
    print("✅ Database and tables created successfully!")

if __name__ == "__main__":
    init_db()