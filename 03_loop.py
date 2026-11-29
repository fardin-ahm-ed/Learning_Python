# losses =[0.9,0.6,0.3,0.1]
# for loss in losses:
#     print(loss)


#While
#infinite loop

# while True:
#     print("Hello")

#finite loop =>5

# count = 1 #iterator
# while count <=5 :#condition cheack
#     print("Hello")
#     count +=1

# print(count)

#Ex:1
#1-100 projonto print koro 
# i = 100 
# while i>=1:
#     print(i)
#     i-=1

# print(i)

#Ex:2
# number = (1,2,9,16,36,49,64,81,100)
# x = 36 

# i = 0 
# while i<len(number):
#     if(number[i]==x):
#         print("Found at idx",i)
#         # continue  #it create infinity loop ,because ....
#         # break
        
#     else:
#         print("Finding")
#     i+=1


# #for loop
# string = "hello"
# #in => membership operator 

# for var in string:
#     print(var)


# for i in range(5):
#     print(i)

# word = "Artificial intelligence"

# #count the number of i's => 5

# count = 0
# for ch in word:
#     if(ch == 'a' or ch=='A' or ch== 'e' or ch== 'E' or ch=='i' or ch=='I' or ch== 'o' or ch=='O' or ch== 'u' or ch== 'U'):
#         count +=1

# print("count of i =", count)

#Range syntex = (start , stop , inreament)

# for i in range(5,1,-1):
#     print(i)


#Print sum of first 'n' natural numbers.
n = int(input("Enter n natural number:"))
sum =0
for i in range (1,n+1):
    sum += i

print(sum)