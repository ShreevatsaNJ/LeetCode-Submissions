class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        lst=list(str(n))
        product=1
        sum_of_nos=0
        for i in lst:
            product*=int(i)
            sum_of_nos+=int(i)
        result=product-sum_of_nos
        return result