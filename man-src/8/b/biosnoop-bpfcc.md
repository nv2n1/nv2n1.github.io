---
title: "biosnoop-bpfcc(8)"
name: "biosnoop-bpfcc"
section: "8"
letter: "b"
url: "/docs/linux/man/8-biosnoop-bpfcc/"
description: "biosnoop – Trace block device I/O and print details incl. issuing PID."
---

<p>biosnoop – Trace block device I/O and print details incl. issuing PID.</p> <h2>SYNOPSIS</h2>
<pre><code>biosnoop [-h] [-Q] [-d DISK] [-P]</code></pre><h2>DESCRIPTION</h2>
<p>This tools traces block device I/O (disk I/O), and prints a one-line summary for each I/O showing various details. These include the latency from the time of issue to the device to its completion, and the PID and process name from when the I/O was first created (which usually identifies the responsible process).</p>
<p>This uses in-kernel eBPF maps to cache process details (PID and comm) by I/O request, as well as a starting timestamp for calculating I/O latency.</p>
<p>This works by tracing various kernel blk_*() functions using dynamic tracing, and will need updating to match any changes to these functions.</p>
<p>This makes use of a Linux 4.4 feature (bpf_perf_event_output()); for kernels older than 4.4, see the version under tools/old, which uses an older mechanism</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-Q</dt> 
<dd>Include a column showing the time spent queued in the OS.</dd> 
<dt>-d DISK</dt> 
<dd>Trace this disk only.</dd> 
<dt>-P</dt> 
<dd>Display block I/O pattern (sequential or random).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all block device I/O and print a summary line per I/O:</dt> 
<dd># <b>biosnoop</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of the I/O completion, in seconds since the first I/O was seen.</dd> 
<dt>COMM</dt> 
<dd>Cached process name, if present. This usually (but isn't guaranteed) to identify the responsible process for the I/O.</dd> 
<dt>PID</dt> 
<dd>Cached process ID, if present. This usually (but isn't guaranteed) to identify the responsible process for the I/O.</dd> 
<dt>DISK</dt> 
<dd>Disk device name.</dd> 
<dt>T</dt> 
<dd>Type of I/O: R = read, W = write. This is a simplification.</dd> 
<dt>SECTOR</dt> 
<dd>Device sector for the I/O.</dd> 
<dt>BYTES</dt> 
<dd>Size of the I/O, in bytes.</dd> 
<dt>QUE(ms)</dt> 
<dd>Time the I/O was queued in the OS before being issued to the device, in milliseconds.</dd> 
<dt>LAT(ms)</dt> 
<dd>Time for the I/O (latency) from the issue to the device, to its completion, in milliseconds.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Since block device I/O usually has a relatively low frequency (&lt; 10,000/s), the overhead for this tool is expected to be negligible. For high IOPS storage systems, test and quantify before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg, Rocky Xing</p> <h2>SEE ALSO</h2>
<p>disksnoop(8), <a href="/docs/linux/man/1-iostat/">iostat</a>(1)</p>
