str1="apple"
str2="pineapple"
common=set(str1)&set(str2)
print("common :", common)
uncommon=set(str1)^set(str2)
print("Un common :", uncommon)
