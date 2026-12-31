---
title: "dnsspoof(8)"
name: "dnsspoof"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnsspoof/"
description: "dnsspoof – forge replies to DNS address / pointer queries"
---

<p>dnsspoof – forge replies to DNS address / pointer queries</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>dnsspoof [-i interface] [-f hostsfile] [expression]</p><h2>DESCRIPTION</h2><p><b>dnsspoof</b> forges replies to arbitrary DNS address / pointer queries on the LAN. This is useful in bypassing hostname-based access controls, or in implementing a variety of man-in-the-middle attacks.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Specify the interface to use.</dd> 
<dt><b>-f </b><i>hostsfile</i></dt> 
<dd>Specify the pathname of a file in <a href="/docs/linux/man/5-hosts/">hosts</a>(5) format. Only one hostname allowed per line (no aliases), although hostnames may contain wildcards (such as <i>*.doubleclick.net</i>).</dd> 
<dt><i>expression</i></dt> 
<dd>Specify a <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8) filter expression to select traffic to sniff.</dd>
</dl>
<p>If no <i>hostsfile</i> is specified, replies will be forged for all address queries on the LAN with an answer of the local machine's IP address.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/dsniff/dnsspoof.hosts</i></dt> 
<dd>Sample hosts file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dsniff/">dsniff</a>(8), <a href="/docs/linux/man/5-hosts/">hosts</a>(5)</p> <h2>AUTHOR</h2>
<pre>Dug Song &lt;dugsong@monkey.org&gt;</pre>
