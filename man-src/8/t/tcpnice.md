---
title: "tcpnice(8)"
name: "tcpnice"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpnice/"
description: "tcpnice – slow down TCP connections on a LAN"
---

<p>tcpnice – slow down TCP connections on a LAN</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>tcpnice [-A] [-I] [-M] [-i interface] expression</p><h2>DESCRIPTION</h2><p><b>tcpnice</b> slows down specified TCP connections on a LAN via &quot;active&quot; traffic shaping.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b></dt> 
<dd>Inject TCP tiny window advertisements.</dd> 
<dt><b>-I</b></dt> 
<dd>Inject ICMP source quench replies.</dd> 
<dt><b>-M</b></dt> 
<dd>Inject ICMP fragmentation-needed replies with tiny next-hop MTUs.</dd> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Specify the interface to listen on.</dd> 
<dt><i>expression</i></dt> 
<dd>Specify a <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8) filter expression to select the connections to slow down.</dd>
</dl>
<p>If no attack type is given, all attacks will be enabled.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dsniff/">dsniff</a>(8), <a href="/docs/linux/man/8-tcpkill/">tcpkill</a>(8)</p> <h2>AUTHOR</h2>
<pre>Dug Song &lt;dugsong@monkey.org&gt;</pre>
