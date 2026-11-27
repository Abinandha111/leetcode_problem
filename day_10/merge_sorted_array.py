"""
You are given two integer arrays nums1 and nums2, sorted in non-decreasing order, 
and two integers m and n, representing the number of elements in nums1 and nums2 respectively.

Merge nums1 and nums2 into a single array sorted in non-decreasing order.

The final sorted array should not be returned by the function, but instead be stored inside the array nums1. 
To accommodate this, nums1 has a length of m + n, 
where the first m elements denote the elements that should be merged, and the last n elements are set to 0 and should be ignored. nums2 has a length of n.
"""


nums1 = [1,2,3]
nums2 = [2,5,6]

m=len(nums1)
n=len(nums2)

nums1[m:]=nums2 # nums1[3:] 1,2,3 = 2,5,6  => 1,2,3,2,5,6

nums1.sort()
print(nums1)




# nums1 = [1,2,3,0,0,0]
# nums2 = [2,5,6]

# m=3
# n=3
        

# i=m-1
# j=n-1
# k=m+n-1

# while j>=0:
#     if i>=0 and nums1[i]>nums2[j]:

#         nums1[k]=nums1[i]
#         i=i-1

#     else:

#         nums1[k]=nums2[j]

#         j=j-1

#     k=k-1
# print(nums1)