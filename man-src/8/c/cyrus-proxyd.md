---
title: "cyrus-proxyd(8)"
name: "cyrus-proxyd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-proxyd/"
description: "proxyd – Cyrus IMAP documentation"
---

<p>proxyd – Cyrus IMAP documentation</p>
<p>Proxyd is a symlink to <i>imapd(8)</i> if you build with murder enabled.</p> <h2>SYNOPSIS</h2>
<pre><code>imapd [ -C config-file ] [ -U uses ] [ -T timeout ] [ -D ]
    [ -H ] [ -s ] [ -N ] [ -p ssf ]</code></pre><h2>DESCRIPTION</h2>
<p><b>imapd</b> is an IMAP4rev1 server. It accepts commands on its standard input and responds on its standard output. It MUST be invoked by <i><a href="/docs/linux/man/8-master/">master</a>(8)</i> with those descriptors attached to a remote client connection.</p>
<p><b>imapd</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p>
<p>If the file <b>msg/shutdown</b> is created under the directory specified in the <b>configdirectory</b> configuration option, then <b>imapd</b> will shut down the connection, sending the first line contained in the file to the client as the reason. New connections are denied.</p>
<p>If the file <b>msg/motd</b> is created under the directory specified in the <b>configdirectory</b> configuration option, then <b>imapd</b> will send the first line contained in the file to clients upon connect as an ALERT message which IMAP-compliant clients are required to display.</p>
<p>This option serves to annoy users mostly. Unfortunately clients tend to connect far more frequently than is apparent, generating a separate server ALERT for each connection. Many clients do not display these properly, if they do anything with them at all.</p>
<p>If the directory <b>log</b>/<i>user</i> exists under the directory specified in the <b>configdirectory</b> configuration option, then <b>imapd</b> will create protocol telemetry logs for sessions authenticating as <i>user</i>.</p>
<p>The telemetry logs will be stored in the <b>log</b>/<i>user</i> directory with a filename of the <b>imapd</b> process-id.</p> <h2>OPTIONS</h2> <dl> 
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
<dd>Tell <b>imapd</b> to expect a HAProxy protocol header from the sender.</dd>
</dl><dl> 
<dt><b>-s</b></dt> 
<dd>Serve IMAP over SSL (imaps). All data to and from <b>imapd</b> is encrypted using the Secure Sockets Layer.</dd>
</dl><dl> 
<dt><b>-N</b></dt> 
<dd>Bypass password checking. (Not recommended unless you know what you're doing.)</dd>
</dl><dl> 
<dt><b>-p ssf</b></dt> 
<dd>Tell <b>imapd</b> that an external layer exists. An <i>SSF</i> (security strength factor) of 1 means an integrity protection layer exists. Any higher SSF implies some form of privacy protection.</dd>
</dl><h2>EXAMPLES</h2>
<p><b>imapd</b> is commonly included in the SERVICES section of <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i> like so:</p> 
<pre>SERVICES {
    <b>imap        cmd=&quot;imapd -U 30&quot; listen=&quot;imap&quot; prefork=0</b>
    <b>imaps       cmd=&quot;imapd -s -U 30&quot; listen=&quot;imaps&quot; prefork=0 maxchild=100</b>
    lmtpunix    cmd=&quot;lmtpd&quot; listen=&quot;/var/run/cyrus/socket/lmtp&quot; prefork=0 maxchild=20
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
