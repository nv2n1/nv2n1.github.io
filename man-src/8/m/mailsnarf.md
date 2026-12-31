---
title: "mailsnarf(8)"
name: "mailsnarf"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mailsnarf/"
description: "mailsnarf – sniff mail messages in Berkeley mbox format"
---

<p>mailsnarf – sniff mail messages in Berkeley mbox format</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>mailsnarf [-i interface | -p pcapfile] [[-v] pattern [expression]]</p><h2>DESCRIPTION</h2><p><b>mailsnarf</b> outputs e-mail messages sniffed from SMTP and POP traffic in Berkeley mbox format, suitable for offline browsing with your favorite mail reader (<a href="/docs/linux/man/1-mail/">mail</a>(1), pine(1), etc.).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Specify the interface to listen on.</dd> 
<dt><b>-p </b><i>pcapfile</i></dt> 
<dd>Process packets from the specified PCAP capture file instead of the network.</dd> 
<dt><b>-v</b></dt> 
<dd>&quot;Versus&quot; mode. Invert the sense of matching, to select non-matching messages.</dd> 
<dt><i>pattern</i></dt> 
<dd>Specify regular expression for message header/body matching.</dd> 
<dt><i>expression</i></dt> 
<dd>Specify a <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8) filter expression to select traffic to sniff.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dsniff/">dsniff</a>(8), <a href="/docs/linux/man/1-mail/">mail</a>(1), pine(1)</p> <h2>AUTHOR</h2>
<pre>Dug Song &lt;dugsong@monkey.org&gt;</pre>
