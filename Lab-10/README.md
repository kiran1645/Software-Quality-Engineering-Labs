4. Lab Tasks  
  
 Manually test any 3 websites and write formal bug reports for any 3 defects you find.  
OUTPUT: 
 
BUG-001 
•	Title: Login form accepts 300+ character input in Username field without maxlength restriction 
•	Project / Module: The Internet Demo App / Authentication Form 
•	Severity: Medium 
•	Priority: Low 
•	Environment: Chrome (latest) | Windows | Test Server ([theinternet.herokuapp.com/login](https://the-internet.herokuapp.com/login)) 
•	Status: Open 
•	Steps to Reproduce: 1. Open [https://the-internet.herokuapp.com/login](https://theinternet.herokuapp.com/login) 2. Enter 300 'a' characters in Username 3. Click Login 
•	Expected Result: Input field should enforce a maxlength cap or reject oversized input with a validation message. 
•	Actual Result: Full 300-character string is accepted before submission; server returns an invalid username flash message. 
•	Attachments: bug001_maxlength.png 
 
BUG-002 
•	Title: No account lockout or rate-limiting after 5 consecutive failed login attempts 
•	Project / Module: Sauce Demo / Authentication & Access Control 
•	Severity: High 
•	Priority: Medium 
•	Environment: Chrome (latest) | Windows | Test Server (saucedemo.com) 
•	Status: Open 
•	Steps to Reproduce: 1. Open [https://www.saucedemo.com](https://www.saucedemo.com) 2. Submit valid username with wrong password 5 times 3. Submit valid credentials 
•	Expected Result: Temporary lockout, rate-limiting, or CAPTCHA after repeated failed attempts. 
•	Actual Result: Each failed attempt shows an invalid credentials error, but no lockout/cooldown triggers and valid login succeeds next. 
•	Attachments: bug002_lockout.png 
 
BUG-003 
•	Title: Text Box form accepts overly long input strings without length validation or overflow handling 
•	Project / Module: DemoQA / Elements - Text Box 
•	Severity: Medium 
•	Priority: Low 
•	Environment: Chrome (latest) | Windows | Test Server ([demoqa.com/textbox](https://demoqa.com/text-box)) 
•	Status: Open 
•	Steps to Reproduce: 1. Open [https://demoqa.com/text-box](https://demoqa.com/text-box) 2. Enter a very long string in Full Name / Current Address 3. Click Submit 
•	Expected Result: Reasonable length limit or clean wrapping/clipping without layout overflow. 
•	Actual Result: Oversized text is accepted and rendered in the output panel without validation feedback. 
•	Attachments: bug003_textbox.png 


 
