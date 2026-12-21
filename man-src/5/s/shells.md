---
title: "shells(5)"
name: "shells"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shells/"
description: "shells – pathnames of valid login shells"
---

<p>shells – pathnames of valid login shells</p> <h2>DESCRIPTION</h2>
<p><i>/etc/shells</i> is a text file which contains the full pathnames of valid login shells. This file is consulted by <b><a href="/docs/linux/man/1-chsh/">chsh</a></b>(1) and available to be queried by other programs.</p>
<p>Be aware that there are programs which consult this file to find out if a user is a normal user; for example, FTP daemons traditionally disallow access to users with shells not included in this file.</p> <h2>FILES</h2>
<p><i>/etc/shells</i></p> <h2>EXAMPLES</h2>
<p><i>/etc/shells</i> may contain the following paths:</p>

<pre><i>/bin/sh</i>
<i>/bin/bash</i>
<i>/bin/csh</i>
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chsh/">chsh</a></b>(1), <b><a href="/docs/linux/man/3-getusershell/">getusershell</a></b>(3), <b><a href="/docs/linux/man/8-pam_shells/">pam_shells</a></b>(8)</p>
