a = 330
b = 330
print("A") if a > b else print("=") if a == b else print("B")
# ______________________________________
username = ""
display_name = username if username else "Guest"
print("Welcome,", display_name)
# ________________________________________
age = 25
is_student = False
has_discount_code = True

if (age < 18 or age > 65) and not is_student or has_discount_code:
  print("Discount applies!")
# ___________________________________________
age = 25
has_license = True

if age >= 18:
  if has_license:
    print("You can drive")
  else:
    print("You need a license")
else:
  print("You are too young to drive")
#   ________________________________________________
username = "Emil"
password = "python123"
is_active = True

if username:
  if password:
    if is_active:
      print("Login successful")
    else:
      print("Account is not active")
  else:
    print("Password required")
else:
  print("Username required")
#   __________________________________________________
age = 16

if age < 18:
  pass 
else:
  print("Access granted")
#   ____________________________________________
# code  challenge
age = 20
if age < 13:
  print("Child")
elif age < 18:
  print("Teenager")
else:
  print("Adult")