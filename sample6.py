score=int(input("score: "))
if(score<35):
    print("grade c ")
elif(score>35 and score<70):
    print("grade b")
elif(score>70 and score<100):
    print("grade a")
else:
    print("invalid score")