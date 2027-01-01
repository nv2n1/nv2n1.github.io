---
title: "cyrus-lmtpproxyd(8)"
name: "cyrus-lmtpproxyd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-lmtpproxyd/"
description: "lmtpproxyd – Cyrus IMAP documentation"
---

<p>lmtpproxyd – Cyrus IMAP documentation</p>
<p>This is a hard linked copy of <i><a href="/docs/linux/man/8-lmtpd/">lmtpd</a>(8)</i>, retained for backwards compatibility from when a murder frontend used its own lmtpd binaries.</p> <h2>SYNOPSIS</h2>
<pre><code>lmtpd [ -C config-file ]  [ -U uses ] [ -T timeout ] [ -D ]
    [ -H ] [ -a ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lmtpd</b> is an LMTP server used to deliver mail to the IMAP mailstore. It accepts commands on its standard input and responds on its standard output. It MUST be invoked by <i><a href="/docs/linux/man/8-master/">master</a>(8)</i> with those descriptors attached to a remote client connection.</p>
<p><b>lmtpd</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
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
<dt><b>-H</b></dt> 
<dd>Tell <b>lmtpd</b> to expect a HAProxy protocol header from the sender.</dd>
</dl><dl> 
<dt><b>-a</b></dt> 
<dd>Preauthorize connections initiated on an internet socket, instead of requiring LMTP AUTH. This should only be used for connections coming from trusted hosts.</dd>
</dl><h2>EXAMPLES</h2>
<p><b>lmtpd</b> is commonly included in the SERVICES section of <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i> like so:</p> 
<pre>SERVICES {
    imap        cmd=&quot;imapd -U 30&quot; listen=&quot;imap&quot; prefork=0
    imaps       cmd=&quot;imapd -s -U 30&quot; listen=&quot;imaps&quot; prefork=0 maxchild=100
    <b>lmtpunix    cmd=&quot;lmtpd&quot; listen=&quot;/var/run/cyrus/socket/lmtp&quot; prefork=0 maxchild=20</b>
    sieve       cmd=&quot;timsieved&quot; listen=&quot;sieve&quot; prefork=0
    notify      cmd=&quot;notifyd&quot; listen=&quot;/var/run/cyrus/socket/notify&quot; proto=&quot;udp&quot; prefork=1
    httpd       cmd=&quot;httpd&quot; listen=8080 prefork=1 maxchild=20
}
</pre>
<h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-master/">master</a>(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
