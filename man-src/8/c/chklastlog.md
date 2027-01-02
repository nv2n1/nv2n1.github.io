---
title: "chklastlog(8)"
name: "chklastlog"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chklastlog/"
description: "chklastlog – check lastlog file for deleted entries"
---

<p>chklastlog – check lastlog file for deleted entries</p>
 <h2>SYNOPSIS</h2>
<pre><code>chklastlog looks for users whose login has been erased from the lastlog database.</code></pre><h2>DESCRIPTION</h2>
<p><b>chklastlog</b> reads all entries from <i>/var/log/wtmp</i> (a database of information about logins and logouts) and checks that every user found in this file has an entry in <i>/var/log/lastlog</i>. It lists any users with logins in <i>wtmp</i> but no <i>lastlogin</i> information. This may suggest the user account has been compromised and the attacker has tried to cover their tracks.</p>
<p><b>chklastlog</b> needs to be able to read <i>/var/log/wtmp</i> and <i>/var/log/lastlogin</i>. Normally these files are world-readable so no special privileges are required.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/var/log/wtmp</i></dt> 
<dd>database of logins and logouts.  </dd> 
<dt><i>/var/log/lastlog</i></dt> 
<dd>database which contains info on the last login of each user.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-wtmp/">wtmp</a></i>(5), <i><a href="/docs/linux/man/1-who/">who</a></i>(1), <i><a href="/docs/linux/man/8-lastlog/">lastlog</a></i>(8), <i><a href="/docs/linux/man/1-last/">last</a></i>(1)</p>
 <h2>LIMITATIONS</h2>
<p><i>wtmp</i> may itself be incomplete because not all programmes record their activity using utmp logging. See <i>wtmp</i>(8).</p>
<p><b>chklastlog</b> will not detect missing entries if the user has logged in after the lastlog entry was deleted.</p>
<p>This program was originally designed to run on SunOS 4.x systems. On other systems the output is undefined.</p>
