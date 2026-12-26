---
title: "aulastlog(8)"
name: "aulastlog"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aulastlog/"
description: "aulastlog – a program similar to lastlog"
---

<p>aulastlog – a program similar to lastlog</p> <h2>SYNOPSIS</h2>
<pre><code>aulastlog [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>aulastlog</b> is a program that prints out the last login for all users of the <b>local</b> machine similar to the way lastlog does. The login-name, port, and last login time will be printed.</p>
<p>If the user has never logged in, the message <b>** Never logged in**</b> will be displayed instead of the port and time.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --user</b></dt> 
<dd>Print the lastlog record for user with specified LOGIN only.</dd> 
<dt><b>--stdin</b></dt> 
<dd>Use stdin as the source of audit records. The audit events must be in the raw format.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lastlog/">lastlog</a></b>(8), <b><a href="/docs/linux/man/8-ausearch/">ausearch</a></b>(8), <b><a href="/docs/linux/man/8-aureport/">aureport</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
