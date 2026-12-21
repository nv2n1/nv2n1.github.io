---
title: "motd(5)"
name: "motd"
section: "5"
letter: "m"
url: "/docs/linux/man/5-motd/"
description: "motd – message of the day"
---

<p>motd – message of the day</p> <h2>DESCRIPTION</h2>
<p>The contents of <i>/etc/motd</i> are displayed by <b><a href="/docs/linux/man/8-pam_motd/">pam_motd</a></b>(8) after a successful login but just before it executes the login shell.</p>
<p>The abbreviation &quot;motd&quot; stands for &quot;message of the day&quot;, and this file has been traditionally used for exactly that (it requires much less disk space than mail to all users).</p>
<p>On Debian GNU/Linux, dynamic content configured at <i>/etc/pam.d/login</i> is also displayed by <i>pam_exec</i>.</p> <h2>FILES</h2>
<p><i>/etc/motd</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-login/">login</a></b>(1), <b><a href="/docs/linux/man/5-issue/">issue</a></b>(5)</p>
