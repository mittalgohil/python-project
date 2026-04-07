#Email Verification using string functions
# email = input("Enter Your Email: ")
# # email.lower()
# k,j,d = 0,0,0
# # print(len(email))
# if(len(email)) >= 6:
#     if email[0].isalpha():
#         if("@" in email) and (email.count("@") == 1):
#             if (email[-4] == ".") ^ (email[-3] == "."):
#                 for i in email:
#                     if i == i.isspace():
#                         k=1
#                     elif i.isalpha():
#                         if i==i.upper():
#                             j=1
#                     elif i.isdigit():
#                         continue
#                     elif i=="_" or i=="." or i=="@":
#                         continue
#                     else:
#                         d=1
#                 if k==1 or j==1 or d==1:
#                     print("Wrong email")
#                 else:
#                     print("Right email" , email)
#             else:
#                 print ("enter valid email")

#         else:
#             print ("enter valid email")
#     else:
#         print("Please enter valid 1")
# else:
#     print("Please enter valid 1")

#Email validation using python ---- RegEx ___________________________________________________________________

import re
email_condition = "^[a-z]+[\._]?[a-z 0-9]+[@]\w+[.]\w{2,3}$"
user_email = input("Enter The Email: ")
if re.search(email_condition,user_email):
    print("Right Email")
else:
    print("Wrong Email")

