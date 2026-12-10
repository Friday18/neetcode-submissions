import array as arr
from itertools import count
from typing import List
import re
from collections import defaultdict

def keep_alphnumeric(s: str) -> str:
    return re.sub(r'[^a-zA-Z0-9]', '', s)


val = arr.array('i',  [1,3,5,8,99])
print(val)

for i in range(0,5):
    print(val[i], end = " ")

for i in val:
    print(i, end = " ")

print("\n------- reverse -------")
for i in range(len(val)-1, -1, -1):
    print(val[i], end = " ")

print("\n------- reverse -------")


val.reverse()

val.insert(2,35)
val.append(100)
val[4] = 50


for i in range(0,len(val)):
    print(val[i], end = " ")

print("\n------- copy -------")
copyArray = arr.array(val.typecode, (i for i in val))
copyArray.reverse()

copyArray.pop(3)

for i in copyArray:
    print(i, end = " ")

sliceArray = val[1:4]
print("\n------- slice -------")
for i in sliceArray:
    print(i,end = " ")

print("\n"+str(val))
print("\n------- reverse -------")
print(val[::-1])

def getInput():
    arr1 = arr.array('i',[])

    n = int(input('Enter the number of elements in the array: '))

    for i in range(0, n):
        arr1.append(int(input('enter next element: ')))

    for x in arr1:
        print(x, end = " ") 


    index = arr1.index(int(input('\nEnter the element to find index: ')))

    print("Index of the element is: ", index)   



def containDup(num: List[int]) -> bool:
    num.sort()
    for  i in range (1, len(num)):
        if num[i] == num[i-1]:
            return True
    return False


containsDuplicate = containDup([1,2,3,4,5,6,7,8,9,10])
containsDuplicate2 = containDup([1,2,3,4,6,6,5,1,9,10,10])
print("containsDuplicate: ", containsDuplicate)
print("containsDuplicate2: ", containsDuplicate2)   


def isAnagram( s: str, t: str) -> bool:
    if len(s) != len(t):
        return False


    mapOfS = {}
    for i in s:
        mapOfS[i] = mapOfS.get(i, 0) + 1
   
    for i in t:
        mapOfS[i] = mapOfS.get(i, 0) - 1

    a = all(value == 0 for value in mapOfS.values())
    return a

print("\n------- isAnagram -------")
print(isAnagram("anagram", "nagaram"))
print(isAnagram("rat", "car"))
print(isAnagram("", ""))
print(isAnagram("a", "ab"))
print(isAnagram("a", "a"))


def twoSum(nums: List[int], target: int) -> List[int]:
    if (len(nums) < 2): 
        return []
    ans:List[int] = []
    for i in range(0, len(nums) -1):
        for j in range(i+1 , len(nums)):
            if (nums[i] + nums[j] == target):
                ans.append(i)
                ans.append(j)
                return ans
    return ans

print("\n------- twoSum -------")
print(twoSum([2,7,11,15], 9))   
print(twoSum([3,2,4], 6))
print(twoSum([3], 6))
print(twoSum([3,3], 6))


def twoSums2(nums:List[int], target:int) -> List[int]:
    seen = {}
    for i, num in enumerate(nums):
        print("i: ", i, " num: ", num)
    print("seen: ", seen)
    for i, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            print(seen[diff],i)
            return [seen[diff],i]
        seen[num] = i
    return []

print("\n------- twoSum2 -------")
print(twoSums2([2,7,11,15], 9))   
# print(twoSums2([3,2,4], 6))
# print(twoSums2([3], 6))
# print(twoSums2([3,3], 6))


def productExceptSelf(nums:List[int]) -> List[int]:
    length = len(nums)
    ans = []
    for i in range(length):
        product = 1
        for j in range(length):
            if (i != j ):
                product = product * nums[j]
        ans.append(product)
    return ans


print("\n------- productExceptSelf -------")
print(productExceptSelf([1,2,4,6]))
print(productExceptSelf([-1,0,1,2,3]))

def productExceptSelf2(nums:List[int]) -> List[int]:
    length = len(nums)
    prefix = [1] * length
    suffix = [1] * length

    for i in range(1, length):
        prefix[i] = prefix[i-1] * nums[i-1]
        print("prefix: ", prefix)

    for i in range(length - 2, -1, -1):
        suffix[i] = suffix[i+1] * nums[i+1]
        print("suffix: ", suffix)

    ans = [prefix[i] * suffix[i] for i in range(length)]
    print("ans: ", ans)
    return ans



print("\n------- productExceptSelf2 -------")
print(productExceptSelf2([1,2,4,6]))
# print(productExceptSelf2([-1,0,1,2,3]))

def getConcatenation(nums: List[int]) -> List[int]:
    return nums + nums

print("\n------- getConcatenation -------")
print(getConcatenation([1,2,3]))
print(getConcatenation([1,2,3,4,5]))


print("\n------- keep_alphnumeric -------")
print(keep_alphnumeric("Hello, World! 123"))

print("\n------- palindrome -------")

def isPalindrome(s: str) -> bool:
    s = s.lower()
    s = keep_alphnumeric(s)
    return s == s[::-1]

print(isPalindrome("A man, a plan, a canal: Panama"))
print(isPalindrome("race a car"))


print("\n------- two sum -------")

def twoSum(nums: List[int], target: int) -> List[int]:
    seen = {}
    for i, num in enumerate(nums):
        if target - num in seen:
            return [nums[seen[target - num]], nums[i]]
        seen[num] = i 

print(twoSum([2,7,11,15], 9))
print(twoSum([3,2,4], 6))

def containDup(num: List[int]) -> bool:
    num.sort()

    for i in range(1,len(num)):
        if num[i] == num[i-1]:
            return True
    return False

def containDup2(num: List[int]) -> bool:
    seen = set()

    for i in num:
        if i in seen:
            return True
        seen.add(i)
    return False

print("\n------- containDup -------")
print(containDup([1,2,3,4,5,6,7,8,9,10]))
print(containDup([1,2,3,4,6,6,5,1,9,10,10]))
print("\n------- containDup2 -------")
print(containDup2([1,2,3,4,5,6,7,8,9,10]))
print(containDup2([1,2,3,4,6,6,5,1,9,10,10]))


def isAnagram( s: str, t: str) -> bool:
    if (len(s) != len(t)):
        return False

    singleMap = {}

    for i in s:
        singleMap[i] = singleMap.get(i,0)+1
    
    for i in t:
        singleMap[i] = singleMap.get(i,0) -1
    
    print (not any(v != 0 for v in singleMap.values()))
    print("---------------singel map end----------------")
    
    mapOfS = {}
    mapOfT = {}

    for i in s:
        mapOfS[i] = mapOfS.get(i, 0) + 1

    for i in t:
        mapOfT[i] = mapOfT.get(i, 0) + 1

    return mapOfS == mapOfT

print("\n------- isAnagram -------")
print(isAnagram("anagram", "nagaram"))
print(isAnagram("rat", "car"))
print(isAnagram("", ""))



print("\n------- groupAnagram -------")

def groupAnagram(strs:list[str]):
    if len(strs) == 0:
        return 0

    ans = defaultdict(list)
    print("ans: ", ans)
    for s in strs:
        key ="".join(sorted(s))
        print("key: ", key, " s: ", s)
        ans[key].append(s)
        print("ans: ", ans)
    print("ans: ", list(ans.values()))

groupAnagram(["eat","tea","tan","ate","nat","bat"])
groupAnagram([""])
groupAnagram(["a"])
groupAnagram(["eat","tea","tan","ate","nat","bat", "batman", "manbat"])



def topKFrequent(nums:List[int], k:int) -> List[int]:
    
    count = {}
    for n in nums:
        count[n] = count.get(n, 0) + 1
    print("count: ", count)
    asorted = sorted(count, key=count.get, reverse=True)
    print("sorted: ", asorted)

    top_k = asorted[:k]

    print("top_k: ", top_k)
    return top_k
    
print("\n------- topKFrequent -------")
topKFrequent([1,1,1,2,2,3], 2)
# topKFrequent([1], 1)


def topKFrequent2(nums:List[int], k:int) -> List[int]:
    count = {}
    for n in nums:
        count[n] = count.get(n,0) + 1

    bucket = [[] for _ in range(len(nums) + 1)]
    print("bucket: ", bucket)

    for num, freq in count.items():
        bucket[freq].append(num)
    print("bucket: ", bucket)

    ans = []
    for nums_at_freq in reversed(bucket):
        print("nums_at_freq: ", nums_at_freq)
        for num in nums_at_freq:
            print("num: ", num)
            if len(ans) < k:
                ans.append(num)
    print("ans: ", ans)


topKFrequent2([1,1,1,2,2,3], 1)


def isPalindrome( s: str) -> bool:      
    s = s.lower()
    s = "".join(ch for ch in s if ch.isalnum())
    return s == s[::-1]



def isPalindrome1( s: str) -> bool:
    pointer1 = 0
    pointer2 = len(s) - 1

    while pointer1 < pointer2:
        if not s[pointer1].isalnum():
            pointer1 += 1
            print("pointer1: ", pointer1, "value s1: ", s[pointer1])
        elif not s[pointer2].isalnum():
            pointer2 -= 1
            print(" pointer2: ", pointer2, "value s2: ", s[pointer2])
       
        elif s[pointer1].lower() == s[pointer2].lower():
            pointer1 +=1
            pointer2 -=1
            print("pointer1: ", pointer1, " pointer2: ", pointer2)
        else:
            return False
    return True


print("\n------- isPalindrome -------")
print("is palindrome:", isPalindrome1("A man, a plan, a canal: Panama"))
print("is palindrome:", isPalindrome1("race a car"))

def twoSum(nums: List[int], target: int) -> List[int]:
    p1 = 0
    p2 = len(nums) - 1

    while p1 < p2:
        sum  = nums[p1] + nums[p2]
        print("p1: ", nums[p1], " p2: ", nums[p2], " sum: ", sum)
        if sum < target:
            p1 += 1
        elif sum > target:
            p2 -= 1
        else:
            return [p1+1,p2+1]
        
print(twoSum([2,7,11,15], 9))
print(twoSum([2,3,4], 6))

def threeSum2(nums: List[int]) -> List[List[int]]:
    nums.sort()
    print("sorted nums: ", nums)

    ans = {}
    for i in range(len(nums)):
        print("i: ", i)
        for j in range(i+1, len(nums)):
            print("j: ", j)
            for k in range(j+1, len(nums)):
               print("k: ", k)
               if nums[i] + nums[j] +nums[k] ==0:
                   ans[tuple([nums[i], nums[j], nums[k]])] = True

    print("ans: ", list(ans.keys()))
    
    seen = ans.keys()
    for s in seen:
        print(s)


def threeSum(nums: List[int]) -> List[List[int]]:
    nums.sort()
    print("sorted nums: ", nums)

    ans = {}
    for i in range(len(nums)):
        p1 = i + 1
        p2 = len(nums) - 1
        while p1 < p2:
            sum = nums[i] + nums[p1] + nums[p2]
        
            if sum == 0:
                ans[(nums[i], nums[p1], nums[p2])] = True
                p1 += 1
                p2 -= 1
            elif sum < 0:
                p1 += 1
            elif sum > 0:
                p2 -= 1
    print("ans: ", list(ans.keys()))      
    return list(ans.keys())



print("\n------- threeSum -------")
threeSum([-1,0,1,2,-1,-4])


def maxArea(height: List[int]) -> int:
    left, right = 0, len(height) - 1
    print("left: ", left, " right: ", right)
    best = 0
    while left < right:
        area = min(height[left], height[right]) * (right - left)
        best = max(best, area)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    print("left: ", left, " right: ", right, " area: ", area, " best: ", best)
    return best

        



print("\n------- maxArea -------")
maxArea([1,8,6,2,5,4,8,3,7])


def maxProfit1(prices: list[int]) -> int:
    max_profit = 0
    for i in prices:
        for j in prices[prices.index(i):]:
            if j - i > max_profit:
                max_profit = j - i
                print("i: ", i, " j: ", j, " max_profit: ", max_profit)

    print("max_profit: ", max_profit)

    return max_profit

print("\n------- maxProfit -------")




def maxProfit(prices: list[int]) -> int:
    max_profit = 0
    min_price = prices[0]

    for price in prices[1:]:
        profit = price - min_price
        max_profit = max(max_profit, profit)
        if price < min_price:
            min_price = price

    return max_profit

print(maxProfit([7,1,5,3,6,4]))
print(maxProfit([7,6,4,3,1]))

def lengthOfLongestSubstring( s: str) -> int:
    charSet = set()
    left = 0
    maxLength = 0

    for right in range(len(s)):
        while s[right] in charSet:
            charSet.remove(s[left])
            left +=1
        charSet.add(s[right])
        maxLength = max(maxLength, right - left + 1)
        print("charSet: ", charSet, " left: ", left, " right: ", right, " maxLength: ", maxLength)

    return maxLength

print("\n------- lengthOfLongestSubstring -------")
print(lengthOfLongestSubstring("abcabcbb"))
# print(lengthOfLongestSubstring("bbbbb"))
# print(lengthOfLongestSubstring("pwwkew"))
