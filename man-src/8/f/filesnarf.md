---
title: "filesnarf(8)"
name: "filesnarf"
section: "8"
letter: "f"
url: "/docs/linux/man/8-filesnarf/"
description: "filesnarf – sniff files from NFS traffic"
---

<p>filesnarf – sniff files from NFS traffic</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>filesnarf [-i interface | -p pcapfile] [[-v] pattern [expression]]</p><h2>DESCRIPTION</h2><p><b>filesnarf</b> saves files sniffed from NFS traffic in the current working directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Specify the interface to listen on.</dd> 
<dt><b>-p </b><i>pcapfile</i></dt> 
<dd>Process packets from the specified PCAP capture file instead of the network.</dd> 
<dt><b>-v</b></dt> 
<dd>&quot;Versus&quot; mode. Invert the sense of matching, to select non-matching files.</dd> 
<dt><i>pattern</i></dt> 
<dd>Specify regular expression for filename matching.</dd> 
<dt><i>expression</i></dt> 
<dd>Specify a <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8) filter expression to select traffic to sniff.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dsniff/">dsniff</a>(8), <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8)</p> <h2>AUTHOR</h2>
<pre>Dug Song &lt;dugsong@monkey.org&gt;</pre>
