---
title: "mini-inetd(1)"
name: "mini-inetd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mini-inetd/"
description: "mini-inetd – small TCP/IP connection dispatcher"
---

<p>mini-inetd – small TCP/IP connection dispatcher</p> <h2>SYNOPSIS</h2>
<pre><code>mini-inetd [-d] [-m maxconnections] [localaddr:]port program [argv0 argv1 ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mini-inetd</b> listens for TCP/IP connections on <i>port</i>. For each connection, <i>program</i> is started with standard input and standard output connected to the socket. If <i>localaddr</i> is given, mini-inetd only listens for connections on the interface specified by that hostname or IP address, otherwise, it listens to all IP interfaces on the machine.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Debug...</dd> 
<dt><b>-m <i>maxconnections</i></b></dt> 
<dd>Exit after <i>maxconnections</i> connections has been handled.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tcpconnect</b>(1), <b>tcplisten</b>(1), <b>inetd</b>(1m).</p> <h2>BUGS</h2>
<p>The names of the options are not yet finalized, and may change at a future release.</p>
