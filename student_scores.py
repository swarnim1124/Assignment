import requests
import matplotlib.pyplot as plt

def get_scores():
    try:
        response = requests.get("https://example.com/api/scores", timeout=5)
        return response.json()
    except:
        print("API not working, using sample data")
        return [
            {"name": "Amit", "score": 85},
            {"name": "Riya", "score": 92},
            {"name": "Karan", "score": 78},
            {"name": "Sneha", "score": 88}
        ]

students = get_scores()

names = []
scores = []
for s in students:
    names.append(s["name"])
    scores.append(s["score"])

average = sum(scores) / len(scores)
print("Average score:", round(average, 2))

plt.bar(names, scores, color="skyblue")
plt.axhline(average, color="red", linestyle="--", label="Average")
plt.xlabel("Student")
plt.ylabel("Score")
plt.title("Student Test Scores")
plt.legend()
plt.show()
