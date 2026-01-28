username  = "student"
entered_password = "python123"
stored_password = "python123"

# login succed if: useraname is not emty AND passwor matches
login_success = (username != "") and (entered_password == stored_password)

if login_success:
    print("login_successful")
else:
    print("logi failed.cehck your credentials.")

answer = "login successfull" if login_success else "login failed"
print(answer)
#special python one liner    