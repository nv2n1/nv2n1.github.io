---
title: "tcpspray.ndisc6(1)"
name: "tcpspray-ndisc6"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpspray-ndisc6/"
description: "tcpspray – TCP/IP bandwidth measurement tool (Discard and Echo client)"
---

<p>tcpspray – TCP/IP bandwidth measurement tool (Discard and Echo client)</p> <h2>SYNOPSIS</h2>
<pre><code>tcpspray [-46ev] [-b block_size] [-d wait_µs] [ -f filename] [-n count] &lt;hostname&gt; [port]</code></pre><h2>DESCRIPTON</h2>
<p><b>tcpspray</b> uses the <i>Discard</i> resp. <i>Echo</i> protocol (RFC 863 resp. RFC 862) to perform bandwidth measurements of <i>TCP</i> sessions between the local system, and a <i>Discard</i> resp. <i>Echo</i> server.</p>
<p>Unix-based hosts can provide a Discard and/or Echo servers with the Internet <i>super-server</i> <b>inetd</b>. On Windows NT, the <i>simple network protocols</i> optional component will do the same.</p>
<p>The name or address of the server node must be specified. tcpspray will automatically try to use IPv6 when available. If not, or if it fails, it will fallback to IPv4. However, tcpspray4 resp. tcpspray6 only try to use IPv4 resp. IPv6.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-4</b> or <b>--ipv4</b></dt> 
<dd>Force usage of TCP over IPv4.  </dd> 
<dt><b>-6</b> or <b>--ipv6</b></dt> 
<dd>Force usage of TCP over IPv6.  </dd> 
<dt><b>-b block_size</b> or <b>--bsize block_size</b></dt> 
<dd>Send block of the specified byte size (default: 1024).  </dd> 
<dt><b>-d wait_µs</b> or <b>--delay wait_µs</b></dt> 
<dd>Waits for the given amount of microseconds after any given was sent before attempting to send the next one. There is no delay by default.  </dd> 
<dt><b>-e</b> or <b>--echo</b></dt> 
<dd>Use the Echo protocol instead of Discard. tcpspray will measure the time required to send data and receive it back, instead of simply sending it.  </dd> 
<dt><b>-f filename</b> or <b>--fill filename</b></dt> 
<dd>Read data from the specified file to fill sent blocks with. If the file is smaller than the size of blocks, or if no file were specified, the remaining trailing bytes are all set to zero.  </dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Display some help and exit.  </dd> 
<dt><b>-n block_count</b> or <b>--count block_count</b></dt> 
<dd>Send the specified amount of data blocks for the measurements (default: 100).  </dd> 
<dt><b>-V</b> or <b>--version</b></dt> 
<dd>Display program version and license and exit.  </dd> 
<dt><b>-v</b> or <b>--verbose</b></dt> 
<dd>Display more verbose informations. In particular, tcpspray will print a dot each time a block is sent. If the Echo protocol is used (option -e), dots will be erased as data is received back.  </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If you get no response while you know the remote host is up, it is most likely that it has no Discard/Echo service running, or that these services are blocked by a firewall. Running tcptraceroute6(8) resp. <a href="/docs/linux/man/8-tcptraceroute/">tcptraceroute</a>(8) toward the IPv6 resp. IPv4 remote host might help detecting such a situation.</p>
 <h2>SECURITY</h2>
<p>tcpspray does not require any privilege to run.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-tcp/">tcp</a>(7), inetd(8), tcptraceroute6(8), <a href="/docs/linux/man/8-tcptraceroute/">tcptraceroute</a>(8)</p>
 <h2>AUTHOR</h2>
<p>Rémi Denis-Courmont &lt;remi at remlab dot net&gt;</p>
<p>http://www.remlab.net/ndisc6/</p>
