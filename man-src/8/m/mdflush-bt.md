---
title: "mdflush.bt(8)"
name: "mdflush-bt"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mdflush-bt/"
description: "mdflush.bt – Trace md flush events. Uses bpftrace/eBPF."
---

<p>mdflush.bt – Trace md flush events. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>mdflush.bt</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces flush events by md, the Linux multiple device driver (software RAID). The timestamp and md device for the flush are printed. Knowing when these flushes happen can be useful for correlation with unexplained spikes in disk latency.</p>
<p>This works by tracing the kernel md_flush_request() function using kernel dynamic tracing, and will need updating to match any changes to this function.</p>
<p>Note that the flushes themselves are likely to originate from higher in the I/O stack, such as from the file systems.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace md flush events:</dt> 
<dd># <b>mdflush.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the flush event (HH:MM:SS).</dd> 
<dt>PID</dt> 
<dd>The process ID that was on-CPU when the event was issued. This may identify the cause of the flush (eg, the &quot;sync&quot; command), but will often identify a kernel worker thread that was managing I/O.</dd> 
<dt>COMM</dt> 
<dd>The command name for the PID.</dd> 
<dt>DEVICE</dt> 
<dd>The md device name.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Expected to be negligible.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>This is a bpftrace version of the bcc tool of the same name. The bcc tool may provide more options and customizations.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>biosnoop.bt(8)</p>
