class Solution:
    def numRabbits(self, answers):
        count={}
        for x in answers:
            count[x]=count.get(x, 0) + 1
        ans=0
        for x in count:
            ans+=((count[x]+x) // (x+1))*(x+1)
        return ans