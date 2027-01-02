---
title: "firejail-login(5)"
name: "firejail-login"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firejail-login/"
description: "login.users – Login file syntax for Firejail"
---

<p>login.users – Login file syntax for Firejail</p>
 <h2>DESCRIPTION</h2>
<p>/etc/firejail/login.users file describes additional arguments passed to the firejail executable upon user logging into a Firejail restricted shell. Each user entry in the file consists of a user name followed by the arguments passed to firejail. The format is as follows:</p>
<p>	user_name: arguments</p>
<p>Example:</p>
<p>	netblue: --net=none --protocol=unix</p>
<p>Wildcard patterns are accepted in the user name field:</p>
<p>	user*: --private</p>
 <h2>RESTRICTED SHELL</h2>
<p>To configure a restricted shell, replace /bin/bash with /usr/bin/firejail in the /etc/passwd file for each user that needs to be restricted. Alternatively, you can specify /usr/bin/firejail using the `adduser` or `usermod` commands:</p>
<p>adduser --shell /usr/bin/firejail username <br/> usermod --shell /usr/bin/firejail username</p>
 <h2>FILES</h2>
<p>/etc/firejail/login.users</p>
 <h2>LICENSE</h2>
<p>Firejail is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Homepage: <a href="https://firejail.wordpress.com">https://firejail.wordpress.com</a></p> <h2>SEE ALSO</h2>
<p><b>firejail</b>(1), <b>firemon</b>(1), <b>firecfg</b>(1), <b>firejail-profile</b>(5), <b>firejail-users</b>(5), <b>jailcheck</b>(1)</p>
