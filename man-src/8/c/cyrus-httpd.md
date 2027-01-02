---
title: "cyrus-httpd(8)"
name: "cyrus-httpd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-httpd/"
description: "httpd – Cyrus IMAP documentation"
---

<p>httpd – Cyrus IMAP documentation</p>
<p>HTTP server process</p> <h2>SYNOPSIS</h2>
<pre><code>httpd [ -C config-file ] [ -U uses ] [ -T timeout ] [ -D ]
    [ -H ] [ -s ] [ -p ssf ] [ -q ]</code></pre><h2>DESCRIPTION</h2>
<p><b>httpd</b> is an HTTP server. It accepts commands on its standard input and responds on its standard output. It MUST be invoked by <i><a href="/docs/linux/man/8-master/">master</a>(8)</i> with those descriptors attached to a remote client connection.</p>
<p><b>httpd</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p>
<p>If the directory <b>&lt;configdirectory&gt;/log/</b><i>user</i> exists, then <b>httpd</b> will create protocol telemetry logs for sessions authenticating as <i>user</i>. The telemetry logs will be stored in the <b>log/</b><i>user</i> directory with a filename of the <b>httpd</b> process-id.</p> <h2>OPTIONS</h2> <dl> 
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
<dd>Tell <b>httpd</b> to expect a HAProxy protocol header from the sender.</dd>
</dl><dl> 
<dt><b>-s</b></dt> 
<dd>Serve HTTP over SSL (https). All data to and from <b>httpd</b> is encrypted using the Secure Sockets Layer.</dd>
</dl><dl> 
<dt><b>-p ssf</b></dt> 
<dd>Tell <b>httpd</b> that an external layer exists. An <i>SSF</i> (security strength factor) of 1 means an integrity protection layer exists. Any higher SSF implies some form of privacy protection.</dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>Ignore quotas on DAV appends. This feature was introduced in version 3.0.</dd>
</dl><h2>EXAMPLES</h2>
<p><b>httpd</b> is commonly included in the SERVICES section of <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i> like so:</p> 
<pre>SERVICES {
    imap        cmd=&quot;imapd -U 30&quot; listen=&quot;imap&quot; prefork=0
    imaps       cmd=&quot;imapd -s -U 30&quot; listen=&quot;imaps&quot; prefork=0 maxchild=100
    lmtpunix    cmd=&quot;lmtpd&quot; listen=&quot;/var/run/cyrus/socket/lmtp&quot; prefork=0 maxchild=20
    sieve       cmd=&quot;timsieved&quot; listen=&quot;sieve&quot; prefork=0
    notify      cmd=&quot;notifyd&quot; listen=&quot;/var/run/cyrus/socket/notify&quot; proto=&quot;udp&quot; prefork=1
    <b>httpd       cmd=&quot;httpd&quot; listen=8080 prefork=1 maxchild=20</b>
}
</pre>
<h2>HISTORY</h2>
<p>A beta release of <b>httpd</b> was first introduced in the <i>caldav</i> branch of Cyrus in version 2.4.17, and was included in the mainline releases beginning in version 2.5.0.</p>
<p>The quota override option, <b>-q</b>, was introduced with Cyrus version 3.0.</p> <h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-master/">master</a>(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
