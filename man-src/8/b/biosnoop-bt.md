---
title: "biosnoop.bt(8)"
name: "biosnoop-bt"
section: "8"
letter: "b"
url: "/docs/linux/man/8-biosnoop-bt/"
description: "biosnoop.bt – Block I/O tracing tool, showing per I/O latency. Uses bpftrace/eBPF."
---

<p>biosnoop.bt – Block I/O tracing tool, showing per I/O latency. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>biosnoop.bt</code></pre><h2>DESCRIPTION</h2>
<p>This is a basic block I/O (disk I/O) tracing tool, showing each I/O event along with the issuing process ID, and the I/O latency. This can be used to investigate disk I/O performance issues.</p>
<p>This tool currently works by dynamic tracing of the blk_account*() kernel functions, which will need updating to match any changes to these functions in future kernels versions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace block I/O events, printing per-line summaries:</dt> 
<dd># <b>biosnoop.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the I/O completion, in milliseconds since program start.</dd> 
<dt>DISK ID</dt> 
<dd>Major and minor device numbers of the disk device.</dd> 
<dt>COMM</dt> 
<dd>Issuing process name. This often identifies the issuing application process, but I/O may be initiated from kernel threads only.</dd> 
<dt>PID</dt> 
<dd>Issuing process ID. This often identifies the issuing application process, but I/O may be initiated from kernel threads only.</dd> 
<dt>LAT(ms)</dt> 
<dd>Per I/O latency.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Since block device I/O usually has a relatively low frequency (&lt; 10,000/s), the overhead for this tool is expected to be negligible. For high IOPS storage systems, test and quantify before use.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>This is a bpftrace version of the bcc tool of the same name. The bcc tool provides more fields.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>opensnoop.bt(8)</p>
