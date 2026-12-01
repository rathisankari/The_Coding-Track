# input= [2,4,6,8,2,10,12,14,16,20]
# output= 16
def Kth_Largest(arr,K):
    arr.sort()
    return(arr[-K])
arr=list(map(int,input().split()))
K=int(input())
print(Kth_Largest(arr,K))
