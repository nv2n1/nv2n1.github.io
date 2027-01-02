---
title: "zlocate(1)"
name: "zlocate"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zlocate/"
description: "zlocate – find a user using Zephyr"
---

<p>zlocate – find a user using Zephyr</p> <h2>SYNOPSIS</h2>
<pre><code>zlocate [ -a | -d ] [ -1 ] [ -p ] user ...</code></pre><h2>DESCRIPTION</h2>
<p><i>Zlocate</i> uses the <i>Zephyr(1)</i> Notification Service to find where a user is currently logged in. If the user is not logged in, or has set his location information such that you do not have access to see it, <i>zlocate</i> prints &quot;Hidden or not logged-in&quot;. Otherwise, each machine that the user is currently logged into is printed, along with the time of login and location. The location is usually the X window system display name of the user's display, but may be the terminal name if he is not using X or for some other reason is only using the terminal interface to <i>zwgc(1).</i></p>
<p>By default, all zlocate requests are authenticated using <i>Kerberos</i>. If you do not have Kerberos tickets, or for some other reason do not want to authenticate, the <b>-d</b> option will turn off authentication. The <b>-a</b> option is the default, authentication on.</p>
<p>When locating multiple users, <i>zlocate</i> will display the user name on a line by itself, followed by the locations for that user. To display the user name on the same line as the output, use the <b>-1</b> option (the numeral one).</p>
<p>To look up multiple users in parallel asynchronously, use the <b>-p</b> option.</p>
 <h2>DIAGNOSTICS</h2>
<p><i>zlocate</i> exits with status zero (0) if at least one user was found, and one (1) if no users were found.</p> <h2>SEE ALSO</h2>
<p>zctl(1), zephyr(1), znol(1), zwgc(1), zhm(8), zephyrd(8), X(1) <br/> Project Athena Technical Plan Section E.4.1, `Zephyr Notification Service'</p> <h2>AUTHORS</h2>
<p>Robert S. French (MIT-Project Athena) <br/> Marc Horowitz (MIT-Project Athena)</p> <h2>RESTRICTIONS</h2>
<p>Copyright (c) 1987,1988 by the Massachusetts Institute of Technology. All Rights Reserved. <br/> <i>zephyr(1)</i> specifies the terms and conditions for redistribution.</p>
