---
title: "type-pwd(1)"
name: "type-pwd"
section: "1"
letter: "t"
url: "/docs/linux/man/1-type-pwd/"
description: "type-pwd – tool which wraps sphinx(1) to get and type a password to an X11 application"
---

<p>type-pwd – tool which wraps sphinx(1) to get and type a password to an X11 application</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>type-pwd username hostname
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>type-pwd combines getpwd(1), exec-on-click(1), and sphinx(1) to create a secure password entry workflow. It first prompts for your master password, then waits for you to click on a password field before typing the password as keystrokes.</p>
<p>This approach ensures that your password never appears in the clipboard where malware could steal it. It also works on websites that disable copy and paste functionality in password fields.</p>
<p>When prompted to click, make sure you click directly in the password entry field where you want the password entered.</p> <h2>REPORTING BUGS</h2>
<p>https://github.com/stef/pwdsphinx/issues/</p> <h2>AUTHOR</h2>
<p>Written by Stefan Marsiske.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Stefan Marsiske. License GPLv3+: GNU GPL version 3 or later https://gnu.org/licenses/gpl.html. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>sphinx(1), exec-on-click(1), getpwd(1)</p>
