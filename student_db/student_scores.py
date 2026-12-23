import requests
import sys
import matplotlib.pyplot as plt
url="http://localhost:8000"
try:
    response=requests.get(url)
    response.raise_for_status()
    data=response.json()
except requests.exceptions.RequestException as e:
    print("Error fetching student score",e)
    sys.exit(1)
print(data)
names=[]
scores=[]
for student in data:
    name=student.get("student","unknown")
    score=student.get("score",0)
    names.append(name)
    scores.append(score)
    print("StudentName:",name)
    print("Score",score)
    print("--------------")
if not scores:
    print("No student score available")
    sys.exit(1)
total=sum(scores)
count=len(scores)
average=total/count
print("Total score:",total)
print("Number of student:",count)
print(f"Class Average:{average:.2f}")
plt.bar(names,scores,color="steelblue")
plt.xlabel("Student Names")
plt.ylabel("Student Scores")
plt.title("Student Test Score")
plt.axhline(y=average,color="red",linestyle="--",label=f"Class Average({average:.2f})")
plt.legend()
plt.savefig("student_scores.png")
plt.show()
