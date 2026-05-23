data={
    "a":6,
    "b":2,
    "u":1,
    "d":4
}

sorted_data=sorted(data.items(),key=lambda x:x[1],reverse=True)
print(sorted_data)