---
title: "biotop-bpfcc(8)"
name: "biotop-bpfcc"
section: "8"
letter: "b"
url: "/docs/linux/man/8-biotop-bpfcc/"
description: "biotop – Block device (disk) I/O by process top."
---

<p>biotop – Block device (disk) I/O by process top.</p> <h2>SYNOPSIS</h2>
<pre><code>biotop [-h] [-C] [-r MAXROWS] [-p PID] [interval] [count]</code></pre><h2>DESCRIPTION</h2>
<p>This is top for disks.</p>
<p>This traces block device I/O (disk I/O), and prints a per-process summary every interval (by default, 1 second). The summary is sorted on the top disk consumers by throughput (Kbytes). The PID and process name shown are measured from when the I/O was first created, which usually identifies the responsible process.</p>
<p>For efficiency, this uses in-kernel eBPF maps to cache process details (PID and comm) by I/O request, as well as a starting timestamp for calculating I/O latency, and the final summary.</p>
<p>This works by tracing various kernel blk_*() functions using dynamic tracing, and will need updating to match any changes to these functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-C</dt> 
<dd>Don't clear the screen.</dd> 
<dt>-r MAXROWS</dt> 
<dd>Maximum number of rows to print. Default is 20.</dd> 
<dt>-p PID</dt> 
<dd>Trace this PID only.</dd> 
<dt>interval</dt> 
<dd>Interval between updates, seconds.</dd> 
<dt>count</dt> 
<dd>Number of interval summaries.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Summarize block device I/O by process, 1 second screen refresh:</dt> 
<dd># <b>biotop</b></dd> 
<dt>Don't clear the screen:</dt> 
<dd># <b>biotop -C</b></dd> 
<dt>5 second summaries, 10 times only:</dt> 
<dd># <b>biotop 5 10</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>loadavg:</dt> 
<dd>The contents of /proc/loadavg</dd> 
<dt>PID</dt> 
<dd>Cached process ID, if present. This usually (but isn't guaranteed) to identify the responsible process for the I/O.</dd> 
<dt>COMM</dt> 
<dd>Cached process name, if present. This usually (but isn't guaranteed) to identify the responsible process for the I/O.</dd> 
<dt>D</dt> 
<dd>Direction: R == read, W == write. This is a simplification.</dd> 
<dt>MAJ</dt> 
<dd>Major device number.</dd> 
<dt>MIN</dt> 
<dd>Minor device number.</dd> 
<dt>DISK</dt> 
<dd>Disk device name.</dd> 
<dt>I/O</dt> 
<dd>Number of I/O during the interval.</dd> 
<dt>Kbytes</dt> 
<dd>Total Kbytes for these I/O, during the interval.</dd> 
<dt>AVGms</dt> 
<dd>Average time for the I/O (latency) from the issue to the device, to its completion, in milliseconds.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Since block device I/O usually has a relatively low frequency (&lt; 10,000/s), the overhead for this tool is expected to be low or negligible. For high IOPS storage systems, test and quantify before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg, Rocky Xing</p> <h2>INSPIRATION</h2>
<p><a href="/docs/linux/man/1-top/">top</a>(1) by William LeFebvre</p> <h2>SEE ALSO</h2>
<p>biosnoop(8), biolatency(8), <a href="/docs/linux/man/1-iostat/">iostat</a>(1)</p>
