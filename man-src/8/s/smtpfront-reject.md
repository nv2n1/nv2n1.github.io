---
title: "smtpfront-reject(8)"
name: "smtpfront-reject"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smtpfront-reject/"
description: "smtpfront – SMTP Front Ends"
---

<p>smtpfront – SMTP Front Ends</p> <h2>SYNOPSIS</h2>
<pre><code>smtpfront</code></pre><h2>DESCRIPTION</h2>
<p>The code for SMTP is divided internally into two sections: front-end and back-end code. The front-end code handles the low-level details of the protocol. The back-end code handles the validation and delivery details in a protocol-independant fashion.</p> <h2>FEATURES</h2>
<p>The following features are common to all SMTP front-ends:</p>
<dl> 
<dt>o</dt> 
<dd>Validates senders and recipients according to ``mailrules'' processing.</dd> 
<dt>o</dt> 
<dd>If <i>$RELAYCLIENT</i> is set, all recipient addresses not rejected by mail rules are allowed, and its contents are appended to each recipient address. Back-end validation is omitted.</dd> 
<dt>o</dt> 
<dd>Handles RFC 2554 SMTP authentication. After authentication all recipients not rejected by mail rules are allowed, and back-end validation is omitted.</dd> 
<dt>o</dt> 
<dd>Automatically handles either bare NL or RFC 821/2821 compliant CR/NL end-of-line conventions.</dd> 
<dt>o</dt> 
<dd>Rejects messages that exceed <i>$DATABYTES</i> bytes in the body.</dd> 
<dt>o</dt> 
<dd>Times out connections after <i>$TIMEOUT</i> seconds of inactivity (defaults to 1200 seconds or 20 minutes), or <i>$SESSION_TIMEOUT</i> seconds after the connection was established (defaults to 86400 seconds or 24 hours).</dd> 
<dt>o</dt> 
<dd>Counts the number of &quot;Received:&quot; and &quot;Delivered-To:&quot; headers, and rejects the message if more than <i>$MAXHOPS</i> of either are seen (defaults to 100).</dd> 
<dt>o</dt> 
<dd>All error responses are logged.</dd> 
<dt>o</dt> 
<dd>Handles (ignores) RFC 1869 extended parameters on the ``RCPT TO:'' and ``MAIL FROM:'' commands.</dd> 
<dt>o</dt> 
<dd>Initial greeting message is configureable by <i>$SMTPGREETING</i>.</dd> 
<dt>o</dt> 
<dd>Rejects bounce messages (messages with an empty envelope sender) that attempt to deliver to multiple recipients.</dd> 
<dt>o</dt> 
<dd>Optionally adds a fixup &quot;Received:&quot; header for hosts that have different incoming and outgoing hostnames or IPs. Set <i>$FIXUP_RECEIVED_HOST</i> and <i>$FIXUP_RECEIVED_IP</i> if you want this header added.</dd>
</dl> <h2>BACK ENDS</h2>
<dl> 
<dt><b>smtpfront-echo</b></dt> 
<dd>Uses the echo backend to simply echo back the sender and recipient parameters, and the size of the data to the client.</dd> 
<dt><b>smtpfront-qmail</b></dt> 
<dd>Uses the ``qmail validation features'' to validate addresses, and the ``qmail backend'' to deliver messages.</dd> 
<dt><b>smtpfront-reject</b></dt> 
<dd>If <i>$SMTPREJECT</i> is set, all SMTP commands are rejected with this message. If the message starts with a &quot;-&quot;, a permanent error number is used and the leading &quot;-&quot; is stripped. If <i>$SMTPREJECT</i> is not set, it execs its command line.</dd>
</dl> <h2>SEE ALSO</h2>
<p>pop3front(8)</p>
<p> <br/> /usr/share/doc/mailfront/html/mailrules.html <br/> /usr/share/doc/mailfront/html/qmail-validate.html <br/> /usr/share/doc/mailfront/html/qmail-backend.html</p>
<p> <br/> http://untroubled.org/mailfront/</p>
