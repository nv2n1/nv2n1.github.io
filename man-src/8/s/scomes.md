---
title: "scomes(8)"
name: "scomes"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scomes/"
description: "scomes – tool for watching system resources"
---

<p>scomes – tool for watching system resources</p> <h2>SYNOPSIS</h2>
<pre><code>scomes -c "binary [binary arguments ...]" [timer]</code></pre><h2>DESCRIPTION</h2>
<p><b>scomes</b> is a simple systemtap script for watching activity of one process. Syscalls count, userspace and kernelspace ticks, read and written bytes, transmitted and received bytes and polling syscalls are measured.</p>

<dl> 
<dt>binary</dt> 
<dd>Binary file to be executed. This process will be watched.</dd> 
<dt>timer</dt> 
<dd>Setting this option causes the script to print out statistic every N seconds. If not provided, the statistics are printed only when watched process terminates.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-tuned/">tuned</a>(8) <a href="/docs/linux/man/8-diskdevstat/">diskdevstat</a>(8) <a href="/docs/linux/man/8-netdevstat/">netdevstat</a>(8) <a href="/docs/linux/man/8-varnetload/">varnetload</a>(8) <a href="/docs/linux/man/1-stap/">stap</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Jan Hutař &lt;jhutar@redhat.com&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://bugzilla.redhat.com/.</p>
