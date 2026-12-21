---
title: "nologin(5)"
name: "nologin"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nologin/"
description: "nologin – prevent unprivileged users from logging into the system"
---

<p>nologin – prevent unprivileged users from logging into the system</p> <h2>DESCRIPTION</h2>
<p>If the file <i>/etc/nologin</i> exists and is readable, <b><a href="/docs/linux/man/1-login/">login</a></b>(1) will allow access only to root. Other users will be shown the contents of this file and their logins will be refused. This provides a simple way of temporarily disabling all unprivileged logins.</p> <h2>FILES</h2>
<p><i>/etc/nologin</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-login/">login</a></b>(1), <b><a href="/docs/linux/man/8-shutdown/">shutdown</a></b>(8)</p>
