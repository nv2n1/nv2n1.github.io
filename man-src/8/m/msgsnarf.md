---
title: "msgsnarf(8)"
name: "msgsnarf"
section: "8"
letter: "m"
url: "/docs/linux/man/8-msgsnarf/"
description: "msgsnarf – sniff chat messages"
---

<p>msgsnarf – sniff chat messages</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>msgsnarf [-i interface | -p pcapfile] [[-v] pattern [expression]]</p><h2>DESCRIPTION</h2><p><b>msgsnarf</b> records selected messages from AOL Instant Messenger, ICQ 2000, IRC, MSN Messenger, or Yahoo Messenger chat sessions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Specify the interface to listen on.</dd> 
<dt><b>-p </b><i>pcapfile</i></dt> 
<dd>Process packets from the specified PCAP capture file instead of the network.</dd> 
<dt><b>-v</b></dt> 
<dd>&quot;Versus&quot; mode. Invert the sense of matching, to select non-matching messages.</dd> 
<dt><i>pattern</i></dt> 
<dd>Specify regular expression for message matching.</dd> 
<dt><i>expression</i></dt> 
<dd>Specify a <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8) filter expression to select traffic to sniff.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dsniff/">dsniff</a>(8)</p> <h2>AUTHOR</h2>
<pre>Dug Song &lt;dugsong@monkey.org&gt;</pre>
