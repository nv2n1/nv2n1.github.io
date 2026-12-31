---
title: "tcpkill(8)"
name: "tcpkill"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpkill/"
description: "tcpkill – kill TCP connections on a LAN"
---

<p>tcpkill – kill TCP connections on a LAN</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>tcpkill [-i interface] [-1...9] expression</p><h2>DESCRIPTION</h2><p><b>tcpkill</b> kills specified in-progress TCP connections (useful for libnids-based applications which require a full TCP 3-whs for TCB creation).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Specify the interface to listen on.</dd> 
<dt><b>-1</b>...<b>9</b></dt> 
<dd>Specify the degree of brute force to use in killing a connection. Fast connections may require a higher number in order to land a RST in the moving receive window. Default is 3.</dd> 
<dt><i>expression</i></dt> 
<dd>Specify a <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8) filter expression to select the connections to kill.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dsniff/">dsniff</a>(8), <a href="/docs/linux/man/8-tcpnice/">tcpnice</a>(8)</p> <h2>AUTHOR</h2>
<pre>Dug Song &lt;dugsong@monkey.org&gt;</pre>
