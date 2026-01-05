# -----------------------------
# SIMPLE JOB MATCHER (UGANDA)
# -----------------------------

# Sample users (job seekers)
users = [
    {
        "id": 1,
        "name": "Joseph",
        "skills": ["driving", "customer care", "mobile money"],
        "education": "UACE",
        "location": "Kampala"
    },
    {
        "id": 2,
        "name": "Sarah",
        "skills": ["python", "data entry", "excel"],
        "education": "Diploma",
        "location": "Gulu"
    }
]

# Sample jobs
jobs = [
    {
        "id": 1,
        "title": "Mobile Money Agent",
        "skills_required": ["customer care", "mobile money"],
        "education": "UCE",
        "location": "Kampala"
    },
    {
        "id": 2,
        "title": "Junior Data Clerk",
        "skills_required": ["excel", "data entry"],
        "education": "Diploma",
        "location": "Any"
    },
    {
        "id": 3,
        "title": "Driver",
        "skills_required": ["driving"],
        "education": "UCE",
        "location": "Kampala"
    }
]

# -----------------------------
# MATCHING LOGIC
# -----------------------------

def normalize(text_list):
    """Make skills lowercase & clean"""
    return [item.lower().strip() for item in text_list]


def match_user_to_jobs(user, jobs):
    print(f"\n🔍 Job matches for {user['name']}:\n")

    user_skills = normalize(user["skills"])

    for job in jobs:
        job_skills = normalize(job["skills_required"])

        matched = set(user_skills) & set(job_skills)
        score = len(matched) / len(job_skills)

        if score >= 0.5:
            print(f"✅ {job['title']}")
            print(f"   Matched skills: {', '.join(matched)}")
            print(f"   Match score: {round(score * 100)}%")

        else:
            print(f"❌ {job['title']} – Not suitable")

        print("-" * 40)


# -----------------------------
# RUN PROGRAM
# -----------------------------

for user in users:
    match_user_to_jobs(user, jobs)
