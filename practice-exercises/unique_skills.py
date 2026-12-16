def unique_skills_count(skills):
    skills_set = set(skills)

    return len(skills_set)

skills = [
    'Python',
    'Node.js',
    'Python',
    'React',
    'Node.js'
]

print(unique_skills_count(skills))