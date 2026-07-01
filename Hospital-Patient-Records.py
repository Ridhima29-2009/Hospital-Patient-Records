import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Patient": [
        "Aman", "Riya", "Rahul", "Sneha",
        "Karan", "Pooja", "Neha", "Arjun"
    ],
    "Age": [
        25, 32, 45, 28,
        36, 50, 41, 29
    ],
    "Department": [
        "Cardiology", "Neurology", "Orthopedics", "Cardiology",
        "Neurology", "Orthopedics", "Cardiology", "Neurology"
    ],
    "Bill": [
        15000, 25000, 18000, 22000,
        30000, 27000, 20000, 16000
    ],
    "Days_Admitted": [
        3, 5, 4, 2,
        6, 5, 3, 2
    ]
}

df = pd.DataFrame(data)

print("Hospital Patient Records")
print(df)

print("\nHead")
print(df.head())

print("\nTail")
print(df.tail())

print("\nInfo")
df.info()

print("\nDescribe")
print(df.describe())

Highest_Hospital_Bill = df["Bill"].max()
print("\nHighest Hospital Bill:", Highest_Hospital_Bill)

Lowest_Hospital_Bill = df["Bill"].min()
print("\nLowest Hospital Bill:", Lowest_Hospital_Bill)

Patient_Highest_Bill = df.loc[df["Bill"].idxmax()]
print("\nPatient with Highest Bill")
print(Patient_Highest_Bill)

Patient_Lowest_Bill = df.loc[df["Bill"].idxmin()]
print("\nPatient with Lowest Bill")
print(Patient_Lowest_Bill)

High_Bill = df[df["Bill"] > 20000]
print("\nPatients with Bill > 20000")
print(High_Bill)

Cardiology_Patients = df[df["Department"] == "Cardiology"]
print("\nCardiology Patients")
print(Cardiology_Patients)

Total_Bill = df.groupby("Department")["Bill"].sum()
print("\nDepartment Wise Total Bill")
print(Total_Bill)

Average_Bill = df.groupby("Department")["Bill"].mean()
print("\nDepartment Wise Average Bill")
print(Average_Bill)

Total_Patients = df["Department"].value_counts()
print("\nNumber of Patients in Each Department")
print(Total_Patients)

df["Medicine Charge"] = df["Bill"] * 0.08

df["Final Bill"] = df["Bill"] + df["Medicine Charge"]

df["Percentage Contribution"] = (
    df["Final Bill"] / df["Final Bill"].sum()
) * 100

print("\nPercentage Contribution")
print(df[["Patient", "Percentage Contribution"]])

df = df.sort_values("Final Bill", ascending=False)
print("\nSorted Data")
print(df)

Patient_High_Bill = df[
    (df["Bill"] > 20000) &
    (df["Days_Admitted"] > 3)
]

print("\nPatients with Bill > 20000 and Days Admitted > 3")
print(Patient_High_Bill)

plt.bar(df["Patient"], df["Final Bill"])
plt.title("Patient VS Final Bill")
plt.xlabel("Patient")
plt.ylabel("Final Bill")
plt.show()

Department_Bill = df.groupby("Department")["Final Bill"].sum()

plt.bar(Department_Bill.index, Department_Bill.values)
plt.title("Department VS Total Bill")
plt.xlabel("Department")
plt.ylabel("Final Bill")
plt.show()