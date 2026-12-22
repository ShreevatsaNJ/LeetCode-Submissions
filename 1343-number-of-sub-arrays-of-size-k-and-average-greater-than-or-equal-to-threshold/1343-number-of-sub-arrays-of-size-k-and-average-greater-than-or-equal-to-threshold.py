class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        count=0
        avg=sum(arr[:k])/k
        if avg>=threshold:
            count+=1
        for i in range(k,len(arr)):
            avg=avg-arr[i-k]/k+arr[i]/k
            if avg>=threshold:
                count+=1
        return count
