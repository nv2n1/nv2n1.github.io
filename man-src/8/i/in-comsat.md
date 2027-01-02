---
title: "in.comsat(8)"
name: "in-comsat"
section: "8"
letter: "i"
url: "/docs/linux/man/8-in-comsat/"
description: "comsat – biff server"
---

<p><code>comsat</code> – biff server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>comsat</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>Comsat</code> is the server process which receives reports of incoming mail and notifies users if they have requested this service. <code>Comsat</code> receives messages on a datagram port associated with the “biff” service specification (see <a href="/docs/linux/man/5-services/">services</a>(5) and <a href="/docs/linux/man/8-inetd/">inetd</a>(8)). The one line messages are of the form:</p>

<p><code>user@mailbox-offset:/path/to/mailbox</code></p>
<p>If the <i>user</i> specified is logged in to the system and the associated terminal has the owner execute bit turned on (by a “<code>biff y</code>”), the <i>offset</i> is used as a seek offset into the appropriate mailbox file and the first 7 lines or 560 characters of the message are printed on the user's terminal. Lines which appear to be part of the message header other than the “From” or “Subject” lines are not included in the output.</p> <h2>FILES</h2>
<dl> 
<dt>/var/run/utmp</dt> 
<dd>to find out who's logged on and on what terminals</dd>
</dl> <h2>SEE ALSO</h2>
<p>biff(1), <a href="/docs/linux/man/8-inetd/">inetd</a>(8)</p> <h2>BUGS</h2>
<p>The message header filtering is prone to error. The density of the information presented is near the theoretical minimum.</p>
<p>Users should be notified of mail which arrives on other machines than the one to which they are currently logged in.</p>
<p>The notification should appear in a separate window so it does not mess up the screen.</p>
<p>Please report bugs to netbug@ftp.uk.linux.org and include diffs/patches, compiler error logs or as complete a bug report as you are able.</p> <h2>HISTORY</h2>
<p>The <code>comsat</code> daemon appeared in 4.2BSD.</p>
