words = ["Python", "java", "C", "javascript", "Go"]
ans1=(list(filter(lambda x:len(x)>3,words)))
print(ans1)
ans2=(list(map(lambda x:x.lower(),ans1)))
print(ans2)
from functools import reduce
ans3=reduce(lambda x,s:x+len(s),ans2,0)
print(ans3)