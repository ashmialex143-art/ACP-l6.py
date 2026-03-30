x=input("enter character:")
if len(x)>1:
    print("\n writer only one character to check")
else:
    if (x>='a' and x<='z')or(x>='A' and x<='Z'):
        print(x +"is alphabet.")
    else:
        print(x +"is noy a alphabet")