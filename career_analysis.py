# Career Analysis Project
# Created for my tech career transition

print("Career Analysis by Filmon")
print("Calgary Tech Career Project - December 2024")
print("-"*40)

# Job data I'm analyzing
jobs = {
    'Python Developer': {'skills': ['Python', 'SQL', 'Git'], 'salary': 85000},
    'Data Analyst': {'skills': ['Python', 'Excel', 'SQL'], 'salary': 75000},
    'IT Support': {'skills': ['Windows', 'Networking'], 'salary': 65000}
}

print("\nTECH CAREERS I'M RESEARCHING:")
for job, details in jobs.items():
    print(f"\n{job}:")
    print(f"  • Key Skills: {', '.join(details['skills'])}")
    print(f"  • Salary: ${details['salary']}")
    

# Python-focused analysis
python_jobs = []
for job, details in jobs.items():
    if 'Python' in details['skills']:
        python_jobs.append(job)

# My personal connection
print("\n" + "-"*40)
print("MY CAREER TRANSITION PLAN")
print("-"*40)
print("1. ✅ Built Python skills (Coursera 2022)")
print("2. ✅ Created practical projects like this")
print("3. 🔄 Seeking Canadian work experience")
print("4. 🎯 Goal: Launch tech career in Calgary")
print("-"*40)
