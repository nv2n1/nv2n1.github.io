---
title: "pop3front-maildir(8)"
name: "pop3front-maildir"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pop3front-maildir/"
description: "pop2front – POP3 Front End"
---

<p>pop2front – POP3 Front End</p> <h2>SYNOPSIS</h2>
<p>pop3front-auth cvm program [ args ... ]</p><p>pop3front-maildir [ default-maildir ]</p><h2>DESCRIPTION</h2>
<p>The POP3 front end is composed of two pieces: an authentication front end and a transfer back-end.</p>
<p>Connections are timed out after <i>$TIMEOUT</i> seconds of inactivity (defaults to 1200 seconds or 20 minutes), or <i>$SESSION_TIMEOUT</i> seconds after the connection was established (defaults to 86400 seconds or 24 hours).</p>
<p><b>pop3front-auth</b> authenticates the username and password sent by the client using the named <i>cvm</i>. If successful, it sets up the environment and executes <i>program</i>. It also offers RFC 1734 complient AUTH support through ``cvm-sasl''.</p>
<p><b>pop3front-maildir</b> serves messages via POP3 out of a maildir. If <i>$MAILBOX</i> is set, its contents are used as the path to the mailbox, otherwise the <i>default-mailbox</i> argument must be present. If <i>$MAX_MESSAGES</i> is set, the total number of accessable messages will be limited to that number. In addition, if either of <i>$MAX_CUR_MESSAGES</i> or <i>$MAX_NEW_MESSAGES</i> are set, the total number of accessable messages in the &quot;cur&quot; and &quot;new&quot; subdirectories respectively will each be limited to that number.</p> <h2>SEE ALSO</h2>
<p>smtpfront(8)</p>
<p> <br/> /usr/share/doc/mailfront/html/cvm-sasl.html</p>
<p> <br/> http://untroubled.org/mailfront/ <br/> http://untroubled.org/cvm/</p>
