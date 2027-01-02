---
title: "getpwd(1)"
name: "getpwd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getpwd/"
description: "getpwd – simple tool that queries a password from a user and writes it to standard output"
---

<p>getpwd – simple tool that queries a password from a user and writes it to standard output</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>getpwd [&quot;prompt&quot;] | sphinx get username hostname
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>getpwd securely prompts for a password using pinentry from the GnuPG project and outputs it to standard output. This approach is safer than echoing passwords directly into commands, as it prevents passwords from appearing in process lists or command history.</p>
<p>The tool supports various pinentry interfaces including curses, GTK, and Qt variants, allowing you to choose the interface that best fits your desktop environment.</p>
<p>The parameter, prompt, specifies the prompt text displayed when asking for the password.</p> <h2>REPORTING BUGS</h2>
<p>https://github.com/stef/pwdsphinx/issues/</p> <h2>AUTHOR</h2>
<p>Written by Stefan Marsiske.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Stefan Marsiske. License GPLv3+: GNU GPL version 3 or later https://gnu.org/licenses/gpl.html. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>sphinx(1)</p>
