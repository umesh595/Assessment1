def solve(nums):
 mp={}
 for x in nums:
    if x%2!=0 and (x%3!=0 or x%5!=0):
        mp[x]="Odd"
    elif x%2==0 and (x%3!=0 or x%5!=0):
        mp[x]="Even"
 return mp
print(solve([10, 15, 20, 25, 30, 35, 40]))