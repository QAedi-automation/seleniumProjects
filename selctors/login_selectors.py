




class LoginSelectors:
    
 # Find the username and password through CSS Selector
    username = "input[id^='username_']"
    password = "input[id^='password_']"

 # Find the login button through name locator
    button = "login"

 # Message
    message = "//p[@id='message' and @role='status']"  