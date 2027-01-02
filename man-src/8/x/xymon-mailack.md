---
title: "xymon-mailack(8)"
name: "xymon-mailack"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymon-mailack/"
description: "xymon-mailack – permit acknowledging alerts via e-mail"
---

<p>xymon-mailack – permit acknowledging alerts via e-mail</p> <h2>SYNOPSIS</h2>
<pre><code>xymon-mailack --env=FILENAME [--debug]</code></pre><h2>DESCRIPTION</h2>
<p>xymon-mailack normally runs as an input mail-filter for the xymon user, e.g. by being called from the xymon users' <i><a href="/docs/linux/man/5-procmailrc/">procmailrc</a>(5)</i> file. xymon-mailack recognizes e-mails that are replies to <i>xymond_alert(8)</i> mail alerts, and converts the reply mail into an acknowledge message that is sent to the Xymon system. This permits an administrator to acknowledge an alert via e-mail.</p>
 <h2>ADDING INFORMATION TO THE REPLY MAIL</h2>
<p>By default, an acknowledgment is valid for 1 hour. If you know in advance that solving the problem is going to take longer, you can change this by adding <b>delay=DURATION</b> to the subject of your mail reply or on a line in the reply message. Duration is in minutes, unless you add a trailing 'h' (for 'hours'), 'd' (for 'days') or 'w' (for 'weeks').</p>
<p>You can also include a message that will show up on the status-page together with the acknowledgment, e.g. to provide an explanation for the issue or some other information to the users. You can either put it at the end of the subject line as <b>msg=Some random text</b>, or you can just enter it in the e-mail as the first non-blank line of text in the mail (a &quot;delay=N&quot; line is ignored when looking for the message text).</p>
 <h2>USE WITH PROCMAIL</h2>
<p>To setup xymon-mailack, create a <b>.procmailrc</b> file in the xymon-users home-directory with the following contents:</p>
<dl> 
 
<dd> <pre>DEFAULT=$HOME/Mailbox
LOGFILE=$HOME/procmail.log
:0
| $HOME/server/bin/xymon-mailack --env=$HOME/server/etc/xymonserver.cfg</pre>  </dd>
</dl> <h2>USE WITH QMAIL</h2>
<p>If you are using Qmail to deliver mail locally, you can run xymon-mailack directly from a <b>.qmail</b> file. Setup the xymon-users .qmail file like this:</p>
<dl> 
 
<dd> <pre>| $HOME/server/bin/xymon-mailack --env=$HOME/server/etc/xymonserver.cfg</pre>  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>--env=FILENAME</dt> 
<dd>Load environment from FILENAME, usually xymonserver.cfg.  </dd> 
<dt>--debug</dt> 
<dd>Don't send a message to xymond, but dump the message to stdout.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymond_alert(8), xymond(8), xymon(7)</p>
