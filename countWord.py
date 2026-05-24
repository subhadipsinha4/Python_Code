word="I am subhadip Sinha a QA Engineers"
words=word.split(" ")
max_count=0
max_word=""

for i in words:
    if len(i)>max_count:
        max_count=len(i)
        max_word=i
print(max_word," ",max_count)
