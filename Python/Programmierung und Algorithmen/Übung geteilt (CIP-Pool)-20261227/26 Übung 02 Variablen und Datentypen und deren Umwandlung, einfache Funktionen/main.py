import numpy as np  # noqa: F401, RUF100


def miles_to_km(miles):
    # comment blablabla
    return miles * 1.60934

def miles_to_m(miles):
    return miles* 1.60934 * 1000

def toSeconds(hours, minutes):
    return hours*3600 + minutes*60

def showTime(seconds):
    showmin = seconds//60
    showsec = seconds%60
    ans = str(showmin) + ":" + str(showsec)
    return ans
    
def countPairs(arr):
    ans = []
    mem = np.array([0] * (len(arr) + 1))  # Initialize array with zeros  # noqa: F841
    for i in range(len(arr)-1):
        if(arr[i] == arr[i+1] and arr[i] != 0): 
            ans.append(arr[i]*10+arr[i])
            # i+=1
            arr[i] = 0
            arr[i+1] = 0
    print("besitzt ", len(ans), " Paare: ")
    for i in range(len(ans)): print(ans[i])
    return 0
        

if __name__ == "__main__":
    # miles = -10
    # print(help(miles_to_km))
    # if miles < 10: print("thats illegal")
    # else:
    #     print(str(miles) + " Meilen sind " + str(miles_to_km(miles))  +" Km")
    # print(toSeconds(5,1))
    # print(showTime(271))
    li = list(map(int,input("Enter elements separated by space: ").split()))
    li.append(0)
    countPairs(li)