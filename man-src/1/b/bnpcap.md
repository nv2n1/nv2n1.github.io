---
title: "bnpcap(1)"
name: "bnpcap"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bnpcap/"
description: "bnpcap"
---

<p>bnpcap</p> <h2>SYNOPSIS</h2>
<pre><code>bnpcap [-d] [-v] &lt;pcap-filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>bnpcap</b> is a utility to decode packet dumps from <b>tcpdump</b> into a developer-readable format</p> <h2>OPTTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print usage information and exit</dd> 
<dt><b>-d</b></dt> 
<dd>Print out debugging information</dd> 
<dt><b>-v</b></dt> 
<dd>Be more verbose</dd>
</dl>
<p>You have to generate the dumps with <b>tcpdump</b> -i &lt;<i>your_interface</i>&gt; -s 2000 -w &lt;<i>pcap-filename</i>&gt;</p> <h2>NOTES</h2>
<p>The current version is available with the bnetd distribution at:</p>

<p><i>http://www.bnetd.org/</i></p> <h2>SEE ALSO</h2>
<p><b>bnetd</b>(1), <b>tcpdump</b>(1)</p> <h2>AUTHOR</h2>
<p>Marco Ziech (mz@gmx.net<i>)</i></p>
