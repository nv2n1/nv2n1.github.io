---
title: "biolatency-bpfcc(8)"
name: "biolatency-bpfcc"
section: "8"
letter: "b"
url: "/docs/linux/man/8-biolatency-bpfcc/"
description: "biolatency – Summarize block device I/O latency as a histogram."
---

<p>biolatency – Summarize block device I/O latency as a histogram.</p> <h2>SYNOPSIS</h2>
<pre><code>biolatency [-h] [-F] [-T] [-Q] [-m] [-D] [-F] [-e] [-j] [-d DISK] [interval [count]]</code></pre><h2>DESCRIPTION</h2>
<p>biolatency traces block device I/O (disk I/O), and records the distribution of I/O latency (time). This is printed as a histogram either on Ctrl-C, or after a given interval in seconds.</p>
<p>The latency of disk I/O operations is measured from when requests are issued to the device up to completion. A -Q option can be used to include time queued in the kernel.</p>
<p>This tool uses in-kernel eBPF maps for storing timestamps and the histogram, for efficiency.</p>
<p>This works by tracing various kernel blk_*() functions using dynamic tracing, and will need updating to match any changes to these functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<p>-h Print usage message.</p>
<dl> 
<dt>-T</dt> 
<dd>Include timestamps on output.</dd> 
<dt>-m</dt> 
<dd>Output histogram in milliseconds.</dd> 
<dt>-D</dt> 
<dd>Print a histogram per disk device.</dd> 
<dt>-F</dt> 
<dd>Print a histogram per set of I/O flags.</dd> 
<dt>-j</dt> 
<dd>Print a histogram dictionary</dd> 
<dt>-e</dt> 
<dd>Show extension summary(total, average)</dd> 
<dt>-d DISK</dt> 
<dd>Trace this disk only</dd> 
<dt>interval</dt> 
<dd>Output interval, in seconds.</dd> 
<dt>count</dt> 
<dd>Number of outputs.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Summarize block device I/O latency as a histogram:</dt> 
<dd># <b>biolatency</b></dd> 
<dt>Print 1 second summaries, 10 times:</dt> 
<dd># <b>biolatency 1 10</b></dd> 
<dt>Print 1 second summaries, using milliseconds as units for the histogram, and</dt> 
<dd>include timestamps on output: # <b>biolatency -mT 1</b></dd> 
<dt>Include OS queued time in I/O time:</dt> 
<dd># <b>biolatency -Q</b></dd> 
<dt>Show a latency histogram for each disk device separately:</dt> 
<dd># <b>biolatency -D</b></dd> 
<dt>Show a latency histogram in a dictionary format:</dt> 
<dd># <b>biolatency -j</b></dd> 
<dt>Also show extension summary(total, average):</dt> 
<dd># <b>biolatency -e</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>usecs</dt> 
<dd>Microsecond range</dd> 
<dt>msecs</dt> 
<dd>Millisecond range</dd> 
<dt>count</dt> 
<dd>How many I/O fell into this range</dd> 
<dt>distribution</dt> 
<dd>An ASCII bar chart to visualize the distribution (count column)</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces kernel functions and maintains in-kernel timestamps and a histogram, which are asynchronously copied to user-space. This method is very efficient, and the overhead for most storage I/O rates (&lt; 10k IOPS) should be negligible. If you have a higher IOPS storage environment, test and quantify the overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg, Rocky Xing</p> <h2>SEE ALSO</h2>
<p>biosnoop(8)</p>
