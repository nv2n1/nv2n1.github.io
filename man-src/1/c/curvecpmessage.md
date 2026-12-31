---

title: "curvecpmessage(1)"
name: "curvecpmessage"
section: "1"
letter: "c"
url: "/docs/linux/man/1-curvecpmessage/"
description: "CurveCP – Message-handling programs"
---

<p>CurveCP – Message-handling programs</p> <h2>SYNOPSIS</h2>
<pre><code>curvecpmessage [-q (optional)] [-Q (optional)] [-v (optional)] [-c (optional)] [-C (optional)] [-s (optional)] [prog]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>CurveCP</b> commands.</p>
<p>A traditional UNIX-style server such as ftpd handles just one network connection, reading input from stdin and writing output to stdout. A &quot;superserver&quot; such as inetd or tcpserver listens for network connections and starts a separate server process for each connection.</p>
<p>The <b>CurveCP</b> command-line tools have an extra level of modularity. The <b>curvecpserver</b> superserver listens for network connections. For each connection, <b>curvecpserver</b> starts the <b>curvecpmessage</b> message handler; <b>curvecpmessage</b> then starts a server such as ftpd. Then ftpd sends a stream of data to <b>curvecpmessage</b>, which in turn sends messages to <b>curvecpserver</b>, which encrypts and authenticates the messages and sends them inside network packets. At the same time <b>curvecpclient</b> receives network packets, verifies and decrypts messages inside the packets, and passes the messages to <b>curvecpmessage</b>; <b>curvecpmessage</b> sends a stream of data to ftpd. The same curvecpmessage tool is also used by <b>curvecpclient</b>.</p>
<p><b>curvecpserver</b> and <b>curvecpclient</b> can use programs other than <b>curvecpmessage</b>. Those programs can directly generate messages in the CurveCP message format without talking to separate tools such as ftpd; or they can support a completely different protocol that reuses CurveCP's cryptographic layer but transmits different kinds of messages.</p> <h2>OPTIONS</h2>
<p>How to use <b>curvecpmessage</b>:</p>
<dl> 
<dt><b>-q</b> <b>optional</b> </dt> 
<dd>no error messages</dd> 
<dt><b>-Q</b> <b>optional</b> </dt> 
<dd>print error messages (default)</dd> 
<dt><b>-v</b> <b>optional</b> </dt> 
<dd>print extra information</dd> 
<dt><b>-c</b> <b>optional</b> </dt> 
<dd>program is a client; server starts first</dd> 
<dt><b>-C</b> <b>optional</b> </dt> 
<dd>program is a client that starts first</dd> 
<dt><b>-s</b> <b>optional</b> </dt> 
<dd>program is a server (default)</dd> 
<dt><b>prog</b> </dt> 
<dd>run this server</dd>
</dl> <h2>SEE ALSO</h2>
<p>curvecpserver (1), curvecpclient (1), inetd (8), tcpserver (1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Sergiusz Pawlowicz debian@pawlowicz.name for the <b>Debian</b> system (and may be used by others). The source of this page is a webpage https://curvecp.org/messageapi.html . Permission is granted to copy, distribute and/or modify this document under public domain.</p>

<p>This manual page was rewritten for the <b>Debian</b> distribution because the original program does not have a manual page.</p>
