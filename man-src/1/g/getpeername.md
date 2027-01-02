---
title: "getpeername(1)"
name: "getpeername"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getpeername/"
description: "getpeername – get name of connected TCP/IP peer"
---

<p>getpeername – get name of connected TCP/IP peer</p> <h2>SYNOPSIS</h2>
<pre><code>getpeername [-n] [-p protocol]</code></pre><h2>DESCRIPTION</h2>
<p><b>getpeername</b> prints the IP address and service name (port number) of the remote peer connected to standard input. The IP address and the service name are printed on the same line, separated by one space.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>Don't translate IP addresses and port numbers to names.</dd> 
<dt><b>-p <i>protocol</i></b></dt> 
<dd>Force getpeername to use <i>protocol</i> as the protocol when translating port numbers to service names. <i>Protocol</i> can be <b>tcp</b> and <b>udp</b>. Normally, getpeername automatically determines what type of socket it is connected to.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getpeername/">getpeername</a></b>(3).</p> <h2>BUGS</h2>
<p>Only works on IP sockets.</p>
