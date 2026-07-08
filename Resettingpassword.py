n=input('New password')
n1=input('Confirm password') 
if n==n1:
    print('Password reset successful')

elif n.casefold()==n1.casefold():
    print('Please check for the cases and try again')
else:
    print('Passwords do not match')
