from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

patients = pd.read_csv(DATA / "patients.csv")
appointments = pd.read_csv(DATA / "appointments.csv", parse_dates=["appointment_date"])

total_patients = patients["patient_id"].nunique()
total_appointments = len(appointments)
completed = (appointments["status"] == "Completed").sum()
completion_rate = completed / total_appointments * 100 if total_appointments else 0
total_revenue = appointments["revenue"].sum()

print("HOSPITAL DATA ANALYSIS - SUMMARY")
print(f"Unique patients: {total_patients}")
print(f"Appointments: {total_appointments}")
print(f"Completed appointments: {completed}")
print(f"Completion rate: {completion_rate:.2f}%")
print(f"Consultation revenue: {total_revenue:,.0f}")

department = appointments.groupby("department").agg(
    appointments=("appointment_id", "count"),
    revenue=("revenue", "sum")
).sort_values("appointments", ascending=False)
print("\nDepartment summary:\n", department)

monthly = appointments.set_index("appointment_date").resample("MS").size()
plt.figure(figsize=(10, 5))
monthly.plot(marker="o")
plt.title("Monthly Appointment Trend")
plt.xlabel("Month")
plt.ylabel("Appointments")
plt.tight_layout()
plt.savefig(OUT / "monthly_appointments.png", dpi=150)
plt.close()

plt.figure(figsize=(9, 5))
department["appointments"].sort_values().plot(kind="barh")
plt.title("Appointments by Department")
plt.xlabel("Appointments")
plt.tight_layout()
plt.savefig(OUT / "appointments_by_department.png", dpi=150)
plt.close()

status = appointments["status"].value_counts()
plt.figure(figsize=(6, 6))
status.plot(kind="pie", autopct="%1.1f%%", ylabel="")
plt.title("Appointment Status Distribution")
plt.tight_layout()
plt.savefig(OUT / "appointment_status.png", dpi=150)
plt.close()

print(f"\nCharts saved to: {OUT}")
