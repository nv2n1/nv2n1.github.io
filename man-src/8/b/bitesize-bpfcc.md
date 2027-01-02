---
title: "bitesize-bpfcc(8)"
name: "bitesize-bpfcc"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bitesize-bpfcc/"
description: "bitesize – Summarize block device I/O size as a histogram – Linux eBPF/bcc."
---

<p>bitesize – Summarize block device I/O size as a histogram - Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>bitesize</code></pre><h2>DESCRIPTION</h2>
<p>Show I/O distribution for requested block sizes, by process name.</p>
<p>This works by tracing block:block_rq_issue and prints a histogram of I/O size.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Count I/O size per process until Ctrl-C is hit:</dt> 
<dd># <b>bitesize</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>Kbtes</dt> 
<dd>Size in kilobytes of range</dd> 
<dt>count</dt> 
<dd>How many I/O fell into this range</dd> 
<dt>distribution</dt> 
<dd>An ASCII bar chart to visualize the distribution (count column)  </dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces a block I/O tracepoint to update a histogram, which is asynchronously copied to user-space. This method is very efficient, and the overhead for most storage I/O rates (&lt; 10k IOPS) should be negligible. If you have a higher IOPS storage environment, test and quantify the overhead before use.</p>
 <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Allan McAleavy</p> <h2>SEE ALSO</h2>
<p>https://github.com/brendangregg/systemtap-lwtools/blob/master/disk/bitesize-nd.stp</p>
