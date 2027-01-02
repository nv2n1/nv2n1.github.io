---
title: "tcplisten(1)"
name: "tcplisten"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcplisten/"
description: "tcplisten – general TCP/IP server"
---

<p>tcplisten – general TCP/IP server</p> <h2>SYNOPSIS</h2>
<pre><code>tcplisten [-irv] [localaddr] port</code></pre><h2>DESCRIPTION</h2>
<p><b>tcplisten</b> waits for a TCP/IP connection on <i>port</i>. If a <i>localaddr</i> parameter is given, <b>tcplisten</b> will bind to that IP address. Otherwise <b>tcplisten</b> will accept connections to any of the local machines IP addresses. Data received from the client is printed on standard output, and data read from standard input is sent to the client. When end-of-file is reached on both standard input and the TCP/IP connection, <b>tcplisten</b> terminates.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Terminate at end-of-file on standard input; don't wait for the client to close the connection.</dd> 
<dt><b>-r</b></dt> 
<dd>Terminate when the remote client closes the connection; don't wait for end-of-file on standard input.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. Prints a message to standard error about the origins (host and port) of the client.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tcpconnect</b>(1), <b><a href="/docs/linux/man/1-telnet/">telnet</a></b>(1), <b>mini-inetd</b>(1), <b>tcpbug</b>(1).</p> <h2>BUGS</h2>
<p>The names of the options are not yet finalized, and may change at a future release.</p>
