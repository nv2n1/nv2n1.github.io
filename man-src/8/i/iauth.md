---
title: "iauth(8)"
name: "iauth"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iauth/"
description: "iauth – The Internet Relay Chat Authentication Program"
---

<p>iauth – The Internet Relay Chat Authentication Program</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>iauth</b></dt> 
<dd>[ <b>-v</b> | <b>-c</b><i> configfile</i> ]</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>iauth</i> is a slave process used by the <i>ircd</i> program to perform the authentication of incoming TCP connections. The <i>ircd</i> program starts <i>iauth</i> upon startup.</p>
<p><i>iauth</i> will close and reopen the log file whenever it receives a user signal 2, SIGUSR2. This is useful to rotate the log file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b><i> filename</i></dt> 
<dd>When this flag is given, the program will read the configuration file specify and validate it. This is useful to check for errors in the setup.</dd> 
<dt><b>-v</b></dt> 
<dd>This option dumps information about the version.</dd>
</dl> <h2>EXAMPLE</h2> <pre>millennium% <b>iauth -c iauth.conf</b>
iauth 2.10
Reading &quot;iauth.conf&quot;
Module(s) loaded:
        rfc931</pre> <h2>COPYRIGHT</h2>
<p>(c) 1998 Christophe Kalt</p>
<p>For full COPYRIGHT see LICENSE file with IRC package.</p> <h2>FILES</h2><p> &quot;iauth.conf&quot;</p> <h2>SEE ALSO</h2>
<p>iauth.conf(5) <a href="/docs/linux/man/8-ircd/">ircd</a>(8)</p> <h2>BUGS</h2>
<p>None... ;-) if somebody finds one, please send mail to ircd-bugs@irc.org</p> <h2>AUTHOR</h2>
<p>Christophe Kalt.</p>
