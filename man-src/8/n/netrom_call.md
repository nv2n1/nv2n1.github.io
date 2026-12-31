---
title: "netrom_call(8)"
name: "netrom_call"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netrom_call/"
description: "ax25_call, netrom_call, rose_call, tcp_call – make an AX.25, NET/ROM, ROSE or TCP connection"
---

<p>ax25_call, netrom_call, rose_call, tcp_call – make an AX.25, NET/ROM, ROSE or TCP connection</p> <h2>SYNOPSIS</h2>
<p>ax25_call [-c] [-i paclen] [-o paclen] port local_call remote_call [digipeaters ...]</p><p>netrom_call [-c] [-i paclen] [-o paclen] port local_call remote_netrom_addr</p><p>rose_call [-c] [-i paclen] [-o paclen] port local_call remote_call remote_rose_addr</p><p>tcp_call [-c] [-i paclen] [-o paclen] remote_addr remote_port</p><h2>DESCRIPTION</h2>
<p><b>ax25_call, netrom_call, rose_call and tcp_call</b> establish an AX.25, NET/ROM, ROSE or a TCP connection in a manner suitable for calling from either the <b>ax25d</b> program directly, or from the <b>node</b> program as an external command. By setting the command line arguments appropriately it is possible to set the local callsign from which the call will be made. No translation of the end of lines is performed by this program.</p>
<p>For <b>netrom_call</b> the remote_netrom_addr parameter may either be in the form of a single callsign or as a NET/ROM alias and callsign pair separated by colon. For example NMCLUS:GB7BPQ.</p>
<p>For <b>rose_call</b> the remote_rose_addr parameter must be in the form of a ten digit ROSE address.</p>
<p>For <b>tcp_call</b> the remote_addr parameter must be a dotted-quad IP address or a hostname and the remote_port must be a service name (see <a href="/docs/linux/man/5-services/">services</a>(5)) or a port number.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Enables zlib based compression on the incoming connection. Compression algorithm is the same as in LinuxNode (see <a href="/docs/linux/man/8-node/">node</a>(8)).</dd> 
<dt><b>-i paclen</b></dt> 
<dd>The maximum frame length to be used on the incoming connection. The default is 256 for ax25_call and rose_call, 236 for netrom_call and 1024 for tcp_call.</dd> 
<dt><b>-o paclen</b></dt> 
<dd>The maximum frame length to be used on the outgoing connection. The default is 256 for ax25_call and rose_call, 236 for netrom_call and 1024 for tcp_call.</dd>
</dl> <h2>FILES</h2>
<p>/etc/ax25/axports <br/> /etc/ax25/nrports <br/> /etc/ax25/rsports</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-ax25/">ax25</a>(4),</b><a href="/docs/linux/man/4-netrom/">netrom</a>(4),<b><a href="/docs/linux/man/4-rose/">rose</a>(4),</b>tcp(4).</p> <h2>AUTHOR</h2>
<p>Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt; <br/> Tomi Manninen OH2BNS &lt;oh2bns@sral.fi&gt;</p>
