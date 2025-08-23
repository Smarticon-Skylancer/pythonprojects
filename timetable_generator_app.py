import random
import pandas as pd

# Step 1: Ask user for subjects and weights
subjects = {}
num_subjects = int(input("How many subjects do you want to add? "))

for i in range(num_subjects):
    name = input(f"Enter subject {i+1} name: ")
    weight = int(input(f"How many times per week should {name} appear? "))
    subjects[name] = weight

# Step 2: Ask user for days
days = input("Enter the days of study separated by commas (e.g. Monday,Tuesday,...): ").split(",")
days = [day.strip() for day in days]

# Step 3: Ask user for study hours
study_hours = input("Enter the study hours separated by commas (e.g. 8pm-9pm,9pm-10pm): ").split(",")
study_hours = [hour.strip() for hour in study_hours]

# Step 4: Create a pool of subjects based on weight
subject_pool = []
for subject, weight in subjects.items():
    subject_pool.extend([subject] * weight)

# Step 5: Shuffle subject pool
random.shuffle(subject_pool)

# Step 6: Fit subjects into timetable
total_slots = len(days) * len(study_hours)

if len(subject_pool) < total_slots:
    print("⚠ Not enough subjects to fill all slots! Adding 'Free' periods.")
    subject_pool.extend(["Free"] * (total_slots - len(subject_pool)))
elif len(subject_pool) > total_slots:
    print("⚠ Too many subjects for the slots! Trimming extra.")
    subject_pool = subject_pool[:total_slots]

# Step 7: Generate timetable
timetable = {}
index = 0
for day in days:
    timetable[day] = {}
    for hour in study_hours:
        timetable[day][hour] = subject_pool[index]
        index += 1

# Step 8: Display in table format
df = pd.DataFrame(timetable)
print("\n📅 Your Generated Timetable:\n")
print(df)

# Step 9: Ask if user wants to save
save_choice = input("\nDo you want to save the timetable? (yes/no): ").strip().lower()

if save_choice == "yes":
    # Save as Excel
    excel_file = "timetable.xlsx"
    df.to_excel(excel_file)
    print(f"✅ Timetable saved as {excel_file}")
    
    # Save as PDF
    try:
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.axis('off')
        table = ax.table(cellText=df.values, colLabels=df.columns, rowLabels=df.index, loc='center')
        table.auto_set_font_size(False)
        table.set_fontsize(10)
        table.scale(1.2, 1.2)
        plt.savefig("timetable.pdf", bbox_inches="tight")
        print("✅ Timetable also saved as timetable.pdf")
    except Exception as e:
        print("⚠ Could not save as PDF. Install matplotlib first with: pip install matplotlib")
