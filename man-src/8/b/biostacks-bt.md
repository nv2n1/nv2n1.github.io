---
title: "biostacks.bt(8)"
name: "biostacks-bt"
section: "8"
letter: "b"
url: "/docs/linux/man/8-biostacks-bt/"
description: "biostacks – Show disk I/O latency with initialization stacks. Uses bpftrace/eBPF."
---

<p>biostacks – Show disk I/O latency with initialization stacks. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>biostacks</code></pre><h2>DESCRIPTION</h2>
<p>This tool shows disk I/O latency histograms for each block I/O initialization path. This can help reveal the reason for different latencies, as some may be created by log flushing, others by application reads, etc.</p>
<p>This works by attaching to block_io_start and block_rq_issue tracepoints.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace disk I/O latency with initialization stacks:</dt> 
<dd># <b>biostacks.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>0th</dt> 
<dd>An initialization kernel stack trace (shown in &quot;@[...]&quot;) is printed before each I/O histogram.</dd> 
<dt>1st, 2nd</dt> 
<dd>This is a range of I/O latency, in microseconds (shown in &quot;[...)&quot; set notation).</dd> 
<dt>3rd</dt> 
<dd>A column showing the count of I/O in this range.</dd> 
<dt>4th</dt> 
<dd>This is an ASCII histogram representing the count column.</dd>
</dl> <h2>OVERHEAD</h2>
<p>The rate of biostacks should be low (bounded by device IOPS), such that the overhead of this tool is expected to be negligible.</p> <h2>SOURCE</h2>
<p>This tool originated from the book &quot;BPF Performance Tools&quot;, published by Addison Wesley (2019):</p>
<dl> 
 
<dd>http://www.brendangregg.com/bpf-performance-tools-book.html</dd>
</dl>
<p>See the book for more documentation on this tool.</p>
<p>This version is in the bpftrace repository:</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>biosnoop.bt(8)</p>
