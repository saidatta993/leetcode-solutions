class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        l=[]
        n=len(num1)
        m=len(num2)
        k=max(m,n)
        carry=0
        for i in range(k):
            d1=0
            if n-i-1>=0:
                d1=int(num1[n-i-1])
            d2=0
            if m-i-1>=0:
                d2=int(num2[m-i-1])
            s=int(d1)+int(d2)+carry
            carry=0
            if s>9:
                carry=s//10
                s=s%10
            s=str(s)
            l.append(s)
        print(l)
        l=l[::-1]
        res="".join(l)
        if carry!=0:
            res=str(carry)+res
        return res
