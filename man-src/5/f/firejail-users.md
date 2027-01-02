---
title: "firejail-users(5)"
name: "firejail-users"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firejail-users/"
description: "firejail.users – Firejail user access database"
---

<p>firejail.users – Firejail user access database</p>
 <h2>DESCRIPTION</h2>
<p>/etc/firejail/firejail.users lists the users allowed to run firejail SUID executable. root user is allowed by default, user nobody is never allowed.</p>
<p>If the user is not allowed to start the sandbox, Firejail will attempt to run the program without sandboxing it.</p>
<p>If the file is not present in the system, all users are allowed to use the sandbox.</p>
<p>Example:</p>
<p>	$ cat /etc/firejail/firejail.users <br/> dustin <br/> lucas <br/> mike <br/> eleven</p>
<p>Use a text editor to add or remove users from the list. You can also use firecfg --add-users command. Example:</p>
<p>	$ sudo firecfg --add-users dustin lucas mike eleven</p>
<p>By default, running firecfg creates the file and adds the current user to the list. Example:</p>
<p>	$ sudo firecfg</p>
<p>See <b>man 1 firecfg</b> for details.</p>
 <h2>ALTERNATIVE SOLUTION</h2>
<p>An alternative way of restricting user access to firejail executable is to create a special firejail user group and allow only users in this group to run the sandbox:</p>
<p>	# addgroup --system firejail <br/> # chown root:firejail /usr/bin/firejail <br/> # chmod 4750 /usr/bin/firejail</p>

 <h2>FILES</h2>
<p>/etc/firejail/firejail.users</p>
 <h2>LICENSE</h2>
<p>Firejail is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Homepage: <a href="https://firejail.wordpress.com">https://firejail.wordpress.com</a></p> <h2>SEE ALSO</h2>
<p><b>firejail</b>(1), <b>firemon</b>(1), <b>firecfg</b>(1), <b>firejail-profile</b>(5), <b>firejail-login</b>(5), <b>jailcheck</b>(1)</p>
