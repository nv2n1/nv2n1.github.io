---
title: "cyrus-smmapd(8)"
name: "cyrus-smmapd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-smmapd/"
description: "smmapd – Cyrus IMAP documentation"
---

<p>smmapd – Cyrus IMAP documentation</p>
<p>Sendmail and Postfix socket map daemon</p> <h2>SYNOPSIS</h2>
<pre><code>smmapd [ -C config-file ]  [ -U uses ] [ -T timeout ] [ -D ] [-p]</code></pre><h2>DESCRIPTION</h2>
<p><b>smmapd</b> is a Sendmail and Postfix socket map daemon which is used to verify that a Cyrus mailbox exists, that it is postable, it is not blocked for the smmapd service in the userdeny database, and it is under quota. It accepts commands on its standard input and responds on its standard output. It MUST be invoked by <i><a href="/docs/linux/man/8-master/">master</a>(8)</i> with those descriptors attached to a remote client connection. The received queries contain map name followed by mailbox, <b>smmapd</b> ignores the map name. Queries with plus addressing, when <i>-p</i> is not passed, return <i>OK</i> when the user has a mailbox with the name after plus, otherwise the result is <i>NOTFOUND</i>. Match for the mailbox after plus is performed case-sensitive, for the address before the plus - depends on <i>lmtp_downcase_rcpt</i>.</p>
<p>The use case is to verify in Sendmail or Postfix if the destination exists, before accepting an email. Then, if <i>autocreate_sieve_folders</i> is set, but the folder does not exist yet, <b>smmapd</b> will return <i>NOTFOUND</i>, unless <i>-p</i> is passed. Another use case is to do something in a Sieve script with emails, based on plus addressing, without delivering them in the correspondent sub-folder. To accept such emails, when the folder with the same name does not exist, <i>-p</i> must be passed.</p>
<p><b>smmapd</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-U uses</b></dt> 
<dd>The maximum number of times that the process should be used for new connections before shutting down. The default is 250.</dd>
</dl><dl> 
<dt><b>-T timeout</b></dt> 
<dd>The number of seconds that the process will wait for a new connection before shutting down. Note that a value of 0 (zero) will disable the timeout. The default is 60.</dd>
</dl><dl> 
<dt><b>-D</b></dt> 
<dd>Run external debugger specified in debug_command.</dd>
</dl><dl> 
<dt><b>-p</b></dt> 
<dd>Skip plus addressing: everything from <i>+</i> until <i>@</i>. When looking up the userdeny database, plus addressing is always skipped, irrespective of this option.</dd>
</dl><h2>EXAMPLES</h2>
<p><b>smmapd</b> is commonly included in the SERVICES section of <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i> like so:</p> 
<pre>SERVICES {
    imap        cmd=&quot;imapd -U 30&quot; listen=&quot;imap&quot; prefork=0
    imaps       cmd=&quot;imapd -s -U 30&quot; listen=&quot;imaps&quot; prefork=0 maxchild=100
    lmtpunix    cmd=&quot;lmtpd&quot; listen=&quot;/var/run/cyrus/socket/lmtp&quot; prefork=0 maxchild=20
    <b>smmap       cmd=&quot;smmapd&quot; listen=&quot;/var/run/cyrus/socket/smmap&quot; prefork=0</b>
    sieve       cmd=&quot;timsieved&quot; listen=&quot;sieve&quot; prefork=0
    notify      cmd=&quot;notifyd&quot; listen=&quot;/var/run/cyrus/socket/notify&quot; proto=&quot;udp&quot; prefork=1
    httpd       cmd=&quot;httpd&quot; listen=8080 prefork=1 maxchild=20
}
</pre>
<h2>FILES</h2>
<p>/etc/imapd.conf, /etc/cyrus.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
