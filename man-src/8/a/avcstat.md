---
title: "avcstat(8)"
name: "avcstat"
section: "8"
letter: "a"
url: "/docs/linux/man/8-avcstat/"
description: "avcstat – Display SELinux AVC statistics"
---

<p>avcstat – Display SELinux AVC statistics</p> <h2>SYNOPSIS</h2>
<pre><code>avcstat [-c] [-f status_file] [interval]</code></pre><h2>DESCRIPTION</h2>
<p>Display SELinux AVC statistics. If the <i>interval</i> parameter is specified, the program will loop, displaying updated statistics every <i>interval</i> seconds. Relative values are displayed by default.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Display the cumulative values.</dd> 
<dt><b>-f</b></dt> 
<dd>Specifies the location of the AVC statistics file, defaulting to <i>/sys/fs/selinux/avc/cache_stats</i>.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;. The program was written by James Morris &lt;jmorris@redhat.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
