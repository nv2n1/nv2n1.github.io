---
title: "diskdevstat(8)"
name: "diskdevstat"
section: "8"
letter: "d"
url: "/docs/linux/man/8-diskdevstat/"
description: "diskdevstat – tool for recording harddisk activity"
---

<p>diskdevstat – tool for recording harddisk activity</p> <h2>SYNOPSIS</h2>
<pre><code>diskdevstat [update interval] [total duration] [display histogram]</code></pre><h2>DESCRIPTION</h2>
<p><b>diskdevstat</b> is a simple systemtap script to record harddisk activity of processes and display statistics for read/write operations.</p>

<dl> 
<dt>update interval</dt> 
<dd>Sets sampling interval in seconds.</dd> 
<dt>total duration</dt> 
<dd>Sets total measurement time in seconds.</dd> 
<dt>display histogram</dt> 
<dd>If this parameter is present, the histogram will be shown at the end of the measurement.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-tuned/">tuned</a>(8) <a href="/docs/linux/man/8-netdevstat/">netdevstat</a>(8) <a href="/docs/linux/man/8-varnetload/">varnetload</a>(8) <a href="/docs/linux/man/8-scomes/">scomes</a>(8) <a href="/docs/linux/man/1-stap/">stap</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Phil Knirsch &lt;pknirsch@redhat.com&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://bugzilla.redhat.com/.</p>
