---
title: "in.uucpd(8)"
name: "in-uucpd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-in-uucpd/"
description: "uucpd, in.uucpd – run uucico from inetd"
---

<p>uucpd, in.uucpd – run uucico from inetd</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/in.uucpd</code></pre><h2>DESCRIPTION</h2>
<p><b>Uucpd</b> is a program run from <b>inetd</b> when inetd detects a connect on the uucp port (usually <i>540</i> ). It uses pam to authenticate users. If access by pam would be granted, and the first six letters of the basename of the shell match the word <i>uucico</i> then an utmp and wtmp entry are written and the users shell is invoked. The uucpd process stays around until <b>uucico</b> exits, then updates the utmp and wtmp files once more.</p>
 <h2>OPTIONS</h2>
<p>None.</p> <h2>NOTES</h2>
<p>Uucico also has the possibility to check for loginname/password itself directly, instead of needing a frontend uucpd. However that does not work if the system has shadow passwords, or any other way of authentication which requires root privileges. Also, no utmp/wtmp records are written.</p>
<p>If you want to define UUCP accounts outside the password file (eg through <i>/etc/uucp/passwd</i> ) you need to call <b>uucico -l</b> from <i>/etc/inetd.conf</i> instead of <b>in.uucpd</b></p>
 <h2>AUTHOR</h2>
<p>Miquel van Smoorenburg (miquels@cistron.nl)</p> <h2>SEE ALSO</h2>
<p><b>inetd</b>(8), <b>inetd.conf</b>(5), <b><a href="/docs/linux/man/8-uucico/">uucico</a></b>(8)</p>
