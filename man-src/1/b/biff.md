---
title: "biff(1)"
name: "biff"
section: "1"
letter: "b"
url: "/docs/linux/man/1-biff/"
description: "biff – be notified if mail arrives and who it is from"
---

<p><code>biff</code> – be notified if mail arrives and who it is from</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>biff</code></td> <td>[<code>ny</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>Biff</code> informs the system whether you want to be notified when mail arrives during the current terminal session.</p>
<p>Options supported by <code>biff</code>:</p>
<dl> 
<dt><code>n</code></dt> 
<dd>Disables notification.</dd> 
<dt><code>y</code></dt> 
<dd>Enables notification.</dd>
</dl>
<p>When mail notification is enabled, the header and first few lines of the message will be printed on your screen whenever mail arrives. A “<code>biff y</code>” command is often included in the file .login or .profile to be executed at each login.</p>
<p><code>Biff</code> operates asynchronously via the comsat(8) service. If that service is not enabled, <code>biff</code> will not do anything. In that case, or for synchronous notification, use the <var>MAIL</var> variable of <a href="/docs/linux/man/1-sh/">sh</a>(1) or the <var>mail</var> variable of <a href="/docs/linux/man/1-csh/">csh</a>(1).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-csh/">csh</a>(1), <a href="/docs/linux/man/1-mail/">mail</a>(1), <a href="/docs/linux/man/1-sh/">sh</a>(1), comsat(8)</p> <h2>HISTORY</h2>
<p>The <code>biff</code> command appeared in 4.0BSD.</p> <h2>BUGS</h2>
<p><a href="/docs/linux/man/1-su/">su</a>(1), and biff don't seem to get on too well. This is probably due to the tty still being owned by the person using su. This can result in “<code>Permission denied</code>” messages when attempting to change the biff status of your session.</p>
<p>Please report bugs to netbug@ftp.uk.linux.org including diffs/patches, compiler error logs or as complete a bug report as is possible.</p>
