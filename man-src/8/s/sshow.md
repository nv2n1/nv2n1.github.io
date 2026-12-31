---
title: "sshow(8)"
name: "sshow"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sshow/"
description: "sshow – SSH traffic analysis tool"
---

<p>sshow – SSH traffic analysis tool</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>sshow [-d] [-i interface | -p pcapfile] [expression]</p><h2>DESCRIPTION</h2><p><b>sshow</b> analyzes encrypted SSH-1 and SSH-2 traffic, identifying authentication attempts, the lengths of passwords entered in interactive sessions, and command line lengths.</p>
<p>The following advisory describes the attacks implemented by <b>sshow</b> in detail:</p>

<p><i>http://www.openwall.com/advisories/OW-003-ssh-traffic-analysis.txt</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Enable verbose debugging output.</dd> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Specify the interface to listen on.</dd> 
<dt><b>-p </b><i>pcapfile</i></dt> 
<dd>Process packets from the specified PCAP capture file instead of the network.</dd> 
<dt><i>expression</i></dt> 
<dd>Specify a <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8) filter expression to select traffic to sniff.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dsniff/">dsniff</a>(8), <a href="/docs/linux/man/8-sshmitm/">sshmitm</a>(8)</p> <h2>AUTHORS</h2>
<pre>Solar Designer &lt;solar@openwall.com&gt;
Dug Song &lt;dugsong@monkey.org&gt;</pre>
