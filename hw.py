def subset(arr, target, index, curr):
    
    if target == 0:
        print("Subset found:", curr)
        return True

    if index == len(arr) or target < 0:
        return False

    if subset(arr, target - arr[index], index + 1, curr + [arr[index]]):
        return True

    if subset(arr, target, index + 1, curr):
        return True

    return False


arr = list(map(int, input("Enter the elements: ").split()))
target = int(input("Enter the target sum: "))

if not subset(arr, target, 0, []):
    print("No subset with given sum exists.")