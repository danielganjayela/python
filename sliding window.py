#sliding window
'''string redux
math redux
its a technique used to solve subarray,substring,continues and conseq

abcabd
cab
ab
bacab
c
#1it maintain a range of window using pointers
2 left'''





#wrte a code to get the maximum size of a substring which has
#vowels where window size is constant 3'''??
def max_vowels(s,k):
    vowels="aeiouAEIOU"
    count=0
    for i in range(k):
        if s[i] in vowels:
            count+=1
    max_count=count
    for i in range(k,len(s)):
        if s[i] in vowels:
            count+=1
        if s[i-k] in vowels:
            count-=1
        max_count=max(max_count,count)
    return max_count
s=input("enter a string:")
k=int(input("enter window size:"))
print("maximum vowels substring size is",max_vowels(s,k))





#find the longest substring without repeating characters'''
'''def lst(s):
    left=max_len=start=0
    seen={}
    for right in range(len(s)):
        if s[right] in seen and seen[s[right]]>=left:
            left=seen[s[right]]+1 #duplicate
        seen[s[right]]=right
        c_len=right-left+1
        if c_len >max_len:
            max_len=c_len
            start=left
    return s[start:start+max_len]
s=input("enter a string:")
print("longest unique substring:",lst(s))'''

#write a code to print the number of substrings in the given string
#using sliding window static range''''
#example:abcabcbb
#output:(3)means abc..size
'''def count_most(s,k):
    left,count=0,0
    freq={}
    for right in range(len(s)):
        freq[s[right]]=freq.get(s[right],0)+1
        while len(freq)> k:
            freq[s[left]]-=1
            if freq[s[left]]==0:
                del freq[s[left]]
            left+=1
        count+=(right-left+1)
    return count
s=input("enter a string:")
k=int(input("enter the size of the slide:"))
result=count_most(s,k)
print("count of substring with atmost",k, "dictinct chars:",result)'''














