text = "mukesh meets nikhil ans nikhil meets rajkumar"

words = text.split()
print(words)

count={}
for word in words:
    if word in count:
        count[word] +=1
    else:
        count[word]=1
        print(count)