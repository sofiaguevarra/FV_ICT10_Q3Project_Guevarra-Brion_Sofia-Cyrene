from pyscript import display, document

def signup(event=None):
#This gets whatever the user puts and allows it to show feedback on the page
   username = document.getElementById("username").value
   password = document.getElementById("password").value
   message = document.getElementById("message")
#We're using isalpha(), which means if the user adds a digit or any symbol, the web won't accepti it and this will appear
#isalpha() only accepts letters
   if not username.isalpha():
       message.innerText = " ❕Username must contain letters only."
   elif not password.isdigit(): #isdigit() only accepts digits, user can't have letters in their password
       message.innerText = "❕Password must contain digits only."
   else: #This will appear if user complies with  the system
       message.innerText = "Account created! 🎉"