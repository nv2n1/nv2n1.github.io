---
title: "bitesize.bt(8)"
name: "bitesize-bt"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bitesize-bt/"
description: "bitesize.bt – Show disk I/O size as a histogram. Uses bpftrace/eBPF."
---

<p>bitesize.bt – Show disk I/O size as a histogram. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>bitesize.bt</code></pre><h2>DESCRIPTION</h2>
<p>This can be used to characterize the distribution of block device (disk) I/O sizes. To study block device I/O in more detail, see biosnoop.bt(8).</p>
<p>This uses the tracepoint:block:block_rq_issue tracepoint, and is a simple example of bpftrace.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace block I/O and summarize as a histogram by process:</dt> 
<dd># <b>bitesize.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>0th</dt> 
<dd>A process name (shown in &quot;@[...]&quot;) is printed before each I/O histogram.</dd> 
<dt>1st, 2nd</dt> 
<dd>This is a range of I/O sizes, in Kbytes (shown in &quot;[...)&quot; set notation).</dd> 
<dt>3rd</dt> 
<dd>A column showing the count of I/O in this range.</dd> 
<dt>4th</dt> 
<dd>This is an ASCII histogram representing the count column.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Since block device I/O usually has a relatively low frequency (&lt; 10,000/s), the overhead for this tool is expected to be low or negligible. For high IOPS storage systems, test and quantify before use.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>This is a bpftrace version of the bcc tool of the same name.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>biosnoop.bt(8)</p>
