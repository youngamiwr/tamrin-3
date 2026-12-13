#برنامه‌ای بنویسید که یک جمله دریافت کند و تعداد تکرار هر کلمه را بشمارد.   
sentence = input("Enter a sentence: ")

words = sentence.split()

count = {}

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

print(count)
