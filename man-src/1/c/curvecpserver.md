---

title: "curvecpserver(1)"
name: "curvecpserver"
section: "1"
letter: "c"
url: "/docs/linux/man/1-curvecpserver/"
description: "CurveCP – Message-handling programs"
---

<p>CurveCP – Message-handling programs</p> <h2>SYNOPSIS</h2>
<pre><code>curvecpserver [-q (optional)] [-Q (optional)] [-v (optional)] [-c n(optional)] [sname] [keydir] [ip] [port] [ext] [prog]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>CurveCP</b> commands.</p>
<p>A traditional UNIX-style server such as ftpd handles just one network connection, reading input from stdin and writing output to stdout. A &quot;superserver&quot; such as inetd or tcpserver listens for network connections and starts a separate server process for each connection.</p>
<p>The <b>CurveCP</b> command-line tools have an extra level of modularity. The <b>curvecpserver</b> superserver listens for network connections. For each connection, <b>curvecpserver</b> starts the <b>curvecpmessage</b> message handler; <b>curvecpmessage</b> then starts a server such as ftpd. Then ftpd sends a stream of data to <b>curvecpmessage</b>, which in turn sends messages to <b>curvecpserver</b>, which encrypts and authenticates the messages and sends them inside network packets. At the same time <b>curvecpclient</b> receives network packets, verifies and decrypts messages inside the packets, and passes the messages to <b>curvecpmessage</b>; <b>curvecpmessage</b> sends a stream of data to ftpd. The same curvecpmessage tool is also used by <b>curvecpclient</b>.</p>
<p><b>curvecpserver</b> and <b>curvecpclient</b> can use programs other than <b>curvecpmessage</b>. Those programs can directly generate messages in the CurveCP message format without talking to separate tools such as ftpd; or they can support a completely different protocol that reuses CurveCP's cryptographic layer but transmits different kinds of messages.</p>
<p>This page explains what programmers have to do to write <b>curvecpmessage</b> replacements that talk to <b>curvecpserver</b> and <b>curvecpclient.</b></p> <h2>Incoming messagess</h2>
<p>File descriptor 8 is a pipe. Read from this pipe a length byte n, between 1 and 68, and a 16*n-byte message. Repeat. The pipe is set to non-blocking mode; be prepared for EAGAIN and EWOULDBLOCK, even in the middle of a message.</p>
<p>This pipe reading must always be active. The <b>curvecpclient</b> and <b>curvecpserver</b> programs assume that every message is read immediately. If you can't handle a message immediately, read it and put it onto a queue. If you don't have queue space, throw the message away; this shouldn't cause trouble, since you have to be able to handle missing messages in any case.</p> <h2>Outgoing messagess</h2>
<p>File descriptor 9 is a pipe. Write to this pipe a length byte n, between 1 and 68, and a 16*n-byte message. Repeat. The pipe is set to non-blocking mode; be prepared for EAGAIN and EWOULDBLOCK, even in the middle of a message.</p>
<p>As a client, do not use length bytes above 40 until a message has arrived from the server. (The messages inside CurveCP Initiate packets are limited to 640 bytes.)</p>
<p>The CurveCP server does not start until it has received a message from the client. Furthermore, the CurveCP server must receive this message within 60 seconds of the client starting up. (The CurveCP Initiate packet is valid for only 60 seconds after the corresponding CurveCP Cookie packet.) This does not mean that the client must start sending messages immediately, but it does mean that waiting for more than a second to send a message is a bad idea.</p> <h2>OPTIONS</h2>
<p>How to use <b>curvecpserver</b>:</p>
<dl> 
<dt><b>-q</b> <b>optional</b> </dt> 
<dd>no error messages</dd> 
<dt><b>-Q</b> <b>optional</b> </dt> 
<dd>print error messages (default)</dd> 
<dt><b>-v</b> <b>optional</b> </dt> 
<dd>print extra information</dd> 
<dt><b>-c n</b> <b>optional</b> </dt> 
<dd>allow at most n clients at once (default 100)</dd> 
<dt><b>sname</b> </dt> 
<dd>server's name</dd> 
<dt><b>keydir</b> </dt> 
<dd>use this public-key directory</dd> 
<dt><b>ip</b> </dt> 
<dd>server's IP address</dd> 
<dt><b>port</b> </dt> 
<dd>server's UDP port</dd> 
<dt><b>ext</b> </dt> 
<dd>server's extension</dd> 
<dt><b>prog</b> </dt> 
<dd>run this server</dd>
</dl> <h2>SEE ALSO</h2>
<p>curvecpmessage (1), curvecpclient (1), inetd (8), tcpserver (1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Sergiusz Pawlowicz debian@pawlowicz.name for the <b>Debian</b> system (and may be used by others). The source of this page is a webpage https://curvecp.org/messageapi.html . Permission is granted to copy, distribute and/or modify this document under public domain.</p>

<p>This manual page was rewritten for the <b>Debian</b> distribution because the original program does not have a manual page.</p>
