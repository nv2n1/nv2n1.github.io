---
title: "cyrus-timsieved(8)"
name: "cyrus-timsieved"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-timsieved/"
description: "timsieved – Cyrus IMAP documentation"
---

<p>timsieved – Cyrus IMAP documentation</p>
<p>CMU hack for getting sieve scripts onto the server</p> <h2>SYNOPSIS</h2>
<pre><code>timsieved [ -C config-file ] [ -H ]</code></pre><h2>DESCRIPTION</h2>
<p><b>timsieved</b> is a server that allows users to remotely manage their sieve scripts kept on the server. It accepts commands on its standard input and responds on its standard output. It MUST be invoked by <i><a href="/docs/linux/man/8-master/">master</a>(8)</i> with those descriptors attached to a remote client connection.</p>
<p>Cyrus admins who authenticate and authorize as themselves (e.g. don't proxy) manage global scripts.</p>
<p><b>timsieved</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 

</dl><dl> 
<dt><b>-H</b></dt> 
<dd>Tell <b>timsievedd</b> to expect a HAProxy protocol header from the sender. <p>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</p> </dd>
</dl><h2>EXAMPLES</h2>
<p><b>timsieved</b> is commonly included in the SERVICES section of <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i> like so:</p> 
<pre>SERVICES {
    imap        cmd=&quot;imapd -U 30&quot; listen=&quot;imap&quot; prefork=0
    imaps       cmd=&quot;imapd -s -U 30&quot; listen=&quot;imaps&quot; prefork=0 maxchild=100
    pop3        cmd=&quot;pop3d -U 30&quot; listen=&quot;pop3&quot; prefork=0
    pop3s       cmd=&quot;pop3d -s -U 30&quot; listen=&quot;pop3s&quot; prefork=0 maxchild=100
    lmtpunix    cmd=&quot;lmtpd&quot; listen=&quot;/var/run/cyrus/socket/lmtp&quot; prefork=0 maxchild=20
    <b>sieve       cmd=&quot;timsieved&quot; listen=&quot;sieve&quot; prefork=0</b>
    notify      cmd=&quot;notifyd&quot; listen=&quot;/var/run/cyrus/socket/notify&quot; proto=&quot;udp&quot; prefork=1
    httpd       cmd=&quot;httpd&quot; listen=8080 prefork=1 maxchild=20
}
</pre>
<h2>FILES</h2>
<p>/etc/imapd.conf, /etc/cyrus.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-master/">master</a>(8)</i>, <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, David Carter (dpc22@cam.ac.uk), Ken Murchison (ken@oceana.com), Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
