---
title: "tcpconnect(1)"
name: "tcpconnect"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpconnect/"
description: "tcpconnect – general TCP/IP client"
---

<p>tcpconnect – general TCP/IP client</p> <h2>SYNOPSIS</h2>
<pre><code>tcpconnect [-irv] [-l localaddr] host port</code></pre><h2>DESCRIPTION</h2>
<p><b>tcpconnect</b> creates a TCP/IP connection to a server running on the machine <i>host</i>, listening to port <i>port</i>. It then reads standard input and sends to the remote server, and data received from the server is printed to standard output. When end-of-file is reached on both standard input and the TCP/IP connection, <b>tcpconnect</b> terminates.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Terminate at end-of-file on standard input; don't wait for the server to close the connection.</dd> 
<dt><b>-r</b></dt> 
<dd>Terminate when the remote server closes the connection; don't wait for end-of-file on standard input.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. Prints a message to standard error when the connection has been established.</dd> 
<dt><b>-l <i>addr</i><b>:</b><i>port</i></b></dt> 
<dd>Bind the local end-point of the connection to IP address <i>addr</i>, TCP port <i>port</i>. Either the IP address or the port, but not both, may be left out, meaning that the operating system gets to choose that part by itself.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tcplisten</b>(1), <b><a href="/docs/linux/man/1-telnet/">telnet</a></b>(1), <b>tcpbug</b>(1).</p> <h2>BUGS</h2>
<p>The names of the options are not yet finalized, and may change at a future release.</p>
