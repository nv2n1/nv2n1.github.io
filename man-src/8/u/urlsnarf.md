---
title: "urlsnarf(8)"
name: "urlsnarf"
section: "8"
letter: "u"
url: "/docs/linux/man/8-urlsnarf/"
description: "urlsnarf – sniff HTTP requests in Common Log Format"
---

<p>urlsnarf – sniff HTTP requests in Common Log Format</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>urlsnarf [-n] [-i interface | -p pcapfile] [[-v] pattern [expression]]</p><h2>DESCRIPTION</h2><p><b>urlsnarf</b> outputs all requested URLs sniffed from HTTP traffic in CLF (Common Log Format, used by almost all web servers), suitable for offline post-processing with your favorite web log analysis tool (analog, wwwstat, etc.).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>Do not resolve IP addresses to hostnames.</dd> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Specify the interface to listen on.</dd> 
<dt><b>-p </b><i>pcapfile</i></dt> 
<dd>Process packets from the specified PCAP capture file instead of the network.</dd> 
<dt><b>-v</b></dt> 
<dd>&quot;Versus&quot; mode. Invert the sense of matching, to select non-matching URLs. Specify the interface to listen on.</dd> 
<dt><i>pattern</i></dt> 
<dd>Specify regular expression for URL matching.</dd> 
<dt><i>expression</i></dt> 
<dd>Specify a <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8) filter expression to select traffic to sniff.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dsniff/">dsniff</a>(8)</p> <h2>AUTHOR</h2>
<pre>Dug Song &lt;dugsong@monkey.org&gt;</pre>
