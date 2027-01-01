---
title: "cyrus-fud(8)"
name: "cyrus-fud"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-fud/"
description: "fud – Cyrus IMAP documentation"
---

<p>fud – Cyrus IMAP documentation</p>
<p>Provide information about user mailboxes</p> <h2>SYNOPSIS</h2>
<pre><code>fud [ -C config-file ] [ -U uses ] [ -T timeout ] [ -D ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fud</b> is a long lived datagram daemon started from master that provides information about when a user last read their mail, when mail last arrived in a user's mailbox, and how many messages are recent for that user.</p>
<p><b>fud</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p>
<p><b>fud</b> will automatically proxy any and all FUD requests to the appropriate backend server if it is running on a Cyrus Murder frontend machine.</p>
<p>To set up the FUD daemon, add this to your cyrus.conf:</p>
<p><b>fud cmd=&quot;fud&quot; listen=&quot;fud&quot; prefork=1 proto=&quot;udp&quot;</b></p>
<p>and to /etc/services:</p>
<p><b>fud 4201/udp # Cyrus IMAP FUD Daemon</b></p> <h3>Client</h3>
<p>There is no specific FUD client. This shows how one might access FUD.</p> 
<pre>#!/usr/bin/perl
use Socket;
print( &quot;Enter fud hostname: &quot; );
$hostname =;
chomp( $hostname );
print( &quot;Enter username to query: &quot; );
$username =;
chomp( $username );
socket( FUD, PF_INET, SOCK_DGRAM, getprotobyname( &quot;udp&quot; ) )
   or die( &quot;failed to create udp socket: $!&quot; );
$ipaddr = inet_aton( $hostname );
$portaddr = sockaddr_in( '4201', $ipaddr );
$fud_query = $username . '|user.' . $username;
send( FUD, &quot;$fud_query&quot;, 0, $portaddr ) == length( $fud_query )
   or die( &quot;failed to send fud query: $!&quot; );
recv( FUD, $fud_response, 512, 0 )
   or die( &quot;recv() failed: $!&quot; );
print( &quot;FUD responded: $fud_response\n&quot; );
exit( 0 );
</pre>
<h2>OPTIONS</h2> <dl> 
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
</dl><h2>FILES</h2>
<p>/etc/imapd.conf, /etc/cyrus.conf</p> <h2>BUGS</h2>
<p>Though not really a bug, <b>fud</b> will silently ignore any requests that it does not consider valid.</p>
<p>Also not really a bug, <b>fud</b> requires that the anonymous user has the 0 (zero) right on the mailbox in question. This is only a &quot;bug&quot; because 0 is not a standard IMAP ACL bit.</p>
<p><b>fud</b> is an experimental interface meant to provide information to build a finger-like service around. Eventually it should be superseded by a more standards-based protocol.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
