---
title: "rblsmtpd(1)"
name: "rblsmtpd"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rblsmtpd/"
description: "rblsmtpd – blocks mail from RBL-listed sites. It works with any SMTP server that can run under tcpserver(1)"
---

<p>rblsmtpd – blocks mail from RBL-listed sites. It works with any SMTP server that can run under <b>tcpserver</b>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>rblsmtpd opts prog</code></pre><h2>DESCRIPTION</h2>
<p><i>opts</i> is a series of getopt-style options. <i>prog</i> consists of one or more arguments.</p>
<p>Normally <b>rblsmtpd</b> runs <i>prog</i>. <i>prog</i> is expected to carry out an SMTP conversation to receive incoming mail messages.</p>
<p>However, <b>rblsmtpd</b> does not invoke <i>prog</i> if it is told to block mail from this client. Instead it carries out its own limited SMTP conversation, temporarily rejecting all attempts to send a message. Meanwhile it prints one line on descriptor 2 to log its activity.</p>
<p><b>rblsmtpd</b> drops the limited SMTP conversation after 60 seconds, even if the client has not quit by then.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t <i>n</i></b></dt> 
<dd>Change the timeout to <i>n</i> seconds.</dd>
</dl>
<p><b>Blocked clients</b></p>
<p>If the $RBLSMTPD environment variable is set and is nonempty, <b>rblsmtpd</b> blocks mail. It uses $RBLSMTPD as an error message for the client. Normally <b>rblsmtpd</b> runs under <b>tcpserver</b>(1); you can use <b><a href="/docs/linux/man/1-tcprules/">tcprules</a></b>(1) to set $RBLSMTPD for selected clients.</p>
<p>If $RBLSMTPD is set and is empty, <b>rblsmtpd</b> does not block mail.</p>
<p>If $RBLSMTPD is not set, <b>rblsmtpd</b> looks up $TCPREMOTEIP in the RBL, and blocks mail if $TCPREMOTEIP is listed. <b>tcpserver</b> sets up $TCPREMOTEIP as the IP address of the remote host.</p>
<dl> 
<dt><b>-r <i>base</i></b></dt> 
<dd>Use <i>base</i> as an RBL source. An IP address <i>a.b.c.d</i> is listed by that source if <i>d.c.b.a.base</i> has a TXT record. <b>rblsmtpd</b> uses the contents of the TXT record as an error message for the client.</dd> 
<dt><b>-a <i>base</i></b></dt> 
<dd>Use <i>base</i> as an anti-RBL source. An IP address <i>a.b.c.d</i> is anti-listed by that source if <i>d.c.b.a.base</i> has an A record. In this case <b>rblsmtpd</b> does not block mail.</dd>
</dl>
<p>You may supply any number of <b>-r</b> and <b>-a</b> options. <b>rblsmtpd</b> tries each source in turn until it finds one that lists or anti-lists $TCPREMOTEIP.</p>
<p>If you want to run your own RBL source or anti-RBL source for <b>rblsmtpd</b>, you can use <b>rbldns</b> from the DNScache (djbdns) package.</p>
<p><b>Temporary errors</b></p>
<p>Normally, if $RBLSMTPD is set, <b>rblsmtpd</b> uses a 451 error code in its limited SMTP conversation. This tells legitimate clients to try again later. It gives innocent relay operators a chance to see the problem, prohibit relaying, get off the RBL, and get the mail delivered.</p>
<p>However, if $RBLSMTPD begins with a hyphen, <b>rblsmtpd</b> removes the hyphen and uses a 553 error code. This tells legitimate clients to bounce the message immediately.</p>
<p>There are several error-handling options for RBL lookups:</p>
<dl> 
<dt><b>-B</b></dt> 
<dd>(Default.) Use a 451 error code for IP addresses listed in the RBL.</dd> 
<dt><b>-b</b></dt> 
<dd>Use a 553 error code for IP addresses listed in the RBL.</dd> 
<dt><b>-C</b></dt> 
<dd>(Default.) Handle RBL lookups in a ``fail-open'' mode. If an RBL lookup fails temporarily, assume that the address is not listed; if an anti-RBL lookup fails temporarily, assume that the address is anti-listed. Unfortunately, a knowledgeable attacker can force an RBL lookup or an anti-RBL lookup to fail temporarily, so that his mail is not blocked.</dd> 
<dt><b>-c</b></dt> 
<dd>Handle RBL lookups in a ``fail-closed'' mode. If an RBL lookup fails temporarily, assume that the address is listed (but use a 451 error code even with -b). If an anti-RBL lookup fails temporarily, assume that the address is not anti-listed (but use a 451 error code even if a subsequent RBL lookup succeeds with -b). Unfortunately, this sometimes delays legitimate mail.</dd>
</dl> <h2>SEE ALSO</h2>
<p>tcpserver(1), <a href="/docs/linux/man/1-tcprules/">tcprules</a>(1), tcprulescheck(1), fixcrio(1), recordio(1), rblsmtpd(1), tcpclient(1), <a href="/docs/linux/man/1-who/">who@</a>(1), <a href="/docs/linux/man/1-date/">date@</a>(1), <a href="/docs/linux/man/1-finger/">finger@</a>(1), <a href="/docs/linux/man/1-http/">http@</a>(1), tcpcat(1), mconnect(1), tcp-environ(5)</p>
<p>http://cr.yp.to/ucspi-tcp.html</p>
