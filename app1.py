password = 'ram'
flag = 'invalid'

for i in password:
    if i.isdecimal():
        flag = 'valid'
        break

print(flag)
print(password.isdecimal())


