"""
questions_hr.py — Universal HR round questions.
Applicable regardless of level (Fresher/Experienced) or track.
"""

HR_BANK = [
    {
        "id": "hr_01",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "Tell me about yourself.",
        "ideal_answer": (
            "A brief summary connecting relevant background, key skills, and what I'm looking for next, "
            "focused on what's relevant to this role rather than a full life history."
        ),
        "keywords": ["background", "skills", "experience", "role", "goal"],
        "min_words": 25,
    },
    {
        "id": "hr_02",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "What are your greatest strengths?",
        "ideal_answer": (
            "I would name a strength relevant to the role, back it up with a specific example of when I "
            "used it, and connect it to the value it would bring to this position."
        ),
        "keywords": ["strength", "example", "specific", "value", "role"],
        "min_words": 20,
    },
    {
        "id": "hr_03",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "What is your biggest weakness?",
        "ideal_answer": (
            "I'd share a genuine area for growth, explain how I'm actively working to improve it, and give "
            "a concrete example of progress rather than a disguised strength."
        ),
        "keywords": ["weakness", "improve", "growth", "example", "progress"],
        "min_words": 20,
    },
    {
        "id": "hr_04",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "Why do you want to work at this company?",
        "ideal_answer": (
            "I would connect specific things about the company's mission, products, or culture to my own "
            "goals and values, showing I've researched them rather than giving a generic answer."
        ),
        "keywords": ["company", "mission", "research", "culture", "goal", "value"],
        "min_words": 20,
    },
    {
        "id": "hr_05",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "Where do you see yourself in five years?",
        "ideal_answer": (
            "I'd describe realistic growth in skills and responsibility that aligns with the trajectory this "
            "role and company can offer, showing ambition without sounding disconnected from the job itself."
        ),
        "keywords": ["growth", "career", "five years", "goal", "skills"],
        "min_words": 20,
    },
    {
        "id": "hr_06",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "Why are you leaving your current job / why did you leave your last job?",
        "ideal_answer": (
            "I would give an honest, professional reason focused on seeking growth or new challenges, "
            "avoiding negativity about the previous employer or colleagues."
        ),
        "keywords": ["growth", "professional", "opportunity", "honest"],
        "min_words": 20,
    },
    {
        "id": "hr_07",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "How do you handle working under pressure or with tight deadlines?",
        "ideal_answer": (
            "I would explain how I prioritize tasks, break work into manageable steps, communicate early "
            "about risks, and stay organized so quality doesn't drop under pressure, ideally with a real example."
        ),
        "keywords": ["pressure", "prioritize", "deadline", "organize", "communicate", "example"],
        "min_words": 20,
    },
    {
        "id": "hr_08",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "Describe your ideal work environment or team culture.",
        "ideal_answer": (
            "I would describe a collaborative environment with clear communication, feedback, and mutual "
            "support, tying it to what actually helps me do good work rather than generic buzzwords."
        ),
        "keywords": ["collaborative", "communication", "feedback", "team", "support"],
        "min_words": 15,
    },
    {
        "id": "hr_09",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "What are your salary expectations?",
        "ideal_answer": (
            "I would give a researched, reasonable range based on market rate for the role and my experience, "
            "while showing flexibility and openness to discuss the full compensation package."
        ),
        "keywords": ["salary", "range", "market rate", "flexible", "negotiate"],
        "min_words": 15,
    },
    {
        "id": "hr_10",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "Do you have any questions for us?",
        "ideal_answer": (
            "I would ask thoughtful questions about the team, growth opportunities, day-to-day work, or "
            "company direction, showing genuine engagement rather than saying 'no' or asking only about pay."
        ),
        "keywords": ["question", "team", "growth", "role", "engage"],
        "min_words": 15,
    },
    {
        "id": "hr_11",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "How do you handle criticism or negative feedback?",
        "ideal_answer": (
            "I would explain that I try to listen without getting defensive, separate the feedback from my "
            "self-worth, ask clarifying questions if needed, and use it to improve, ideally with an example."
        ),
        "keywords": ["feedback", "listen", "improve", "constructive", "example"],
        "min_words": 20,
    },
    {
        "id": "hr_12",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "Are you willing to relocate or work in a hybrid/remote setup?",
        "ideal_answer": (
            "I would give a clear, honest answer about my flexibility on location and working arrangement, "
            "based on my actual constraints and preferences."
        ),
        "keywords": ["relocate", "remote", "hybrid", "flexible", "honest"],
        "min_words": 10,
    },
    {
        "id": "hr_13",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "Tell me about a time you worked in a team to achieve a goal.",
        "ideal_answer": (
            "I would describe the team's goal, my specific contribution, how the team collaborated or "
            "resolved disagreements, and the outcome achieved together."
        ),
        "keywords": ["team", "goal", "contribution", "collaborate", "outcome"],
        "min_words": 25,
    },
    {
        "id": "hr_14",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "What motivates you at work?",
        "ideal_answer": (
            "I would describe genuine motivators like solving meaningful problems, learning new skills, or "
            "seeing the impact of my work, connected to something specific I've experienced."
        ),
        "keywords": ["motivate", "impact", "learn", "meaningful", "example"],
        "min_words": 15,
    },
    {
        "id": "hr_15",
        "category": "HR",
        "track": "HR",
        "level": "Any",
        "type": "hr",
        "question": "How do you prioritize tasks when everything seems urgent?",
        "ideal_answer": (
            "I would explain a method like evaluating impact and deadlines, communicating with stakeholders "
            "about trade-offs, and focusing on the highest-impact work first."
        ),
        "keywords": ["prioritize", "impact", "deadline", "stakeholder", "urgent"],
        "min_words": 15,
    },
]


def get_hr_questions(n=None):
    import random
    pool = list(HR_BANK)
    random.shuffle(pool)
    return pool[:n] if n else pool
