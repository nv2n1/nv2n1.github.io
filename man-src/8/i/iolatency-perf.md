---
title: "iolatency-perf(8)"
name: "iolatency-perf"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iolatency-perf/"
description: "iolatency – summarize block device I/O latency as a histogram. Uses Linux ftrace."
---

<p>iolatency – summarize block device I/O latency as a histogram. Uses Linux ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>iolatency [-hQT] [-d device] [-i iotype] [interval [count]]</code></pre><h2>DESCRIPTION</h2>
<p>This shows the distribution of latency, allowing modes and latency outliers to be identified and studied. For more details of block device I/O, use iosnoop(8).</p>
<p>This is a proof of concept tool using ftrace, and involves user space processing and related overheads. See the OVERHEAD section.</p>
<p>NOTE: Due to the way trace buffers are switched per interval, there is the possibility of losing a small number of I/O (usually less than 1%). The summary therefore shows the general distribution, but may be slightly incomplete. If 100% of I/O must be studied, use iosnoop(8) and post-process. Also note that I/O may be missed when the trace buffer is full: see the interval section in OPTIONS.</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>FTRACE CONFIG, and the tracepoints block:block_rq_issue and block:block_rq_complete, which you may already have enabled and available on recent Linux kernels. And awk.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d device</dt> 
<dd>Only show I/O issued by this device. (eg, &quot;202,1&quot;). This matches the DEV column in the iolatency output, and is filtered in-kernel.</dd> 
<dt>-i iotype</dt> 
<dd>Only show I/O issued that matches this I/O type. This matches the TYPE column in the iolatency output, and wildcards (&quot;*&quot;) can be used at the beginning or end (only). Eg, &quot;*R*&quot; matches all reads. This is filtered in-kernel.</dd> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-Q</dt> 
<dd>Include block I/O queueing time. This uses block I/O queue insertion as the start tracepoint (block:block_rq_insert), instead of block I/O issue (block:block_rq_issue).</dd> 
<dt>-T</dt> 
<dd>Include timestamps with each summary output.</dd> 
<dt>interval</dt> 
<dd>Interval between summary histograms, in seconds. <p>During the interval, trace output will be buffered in-kernel, which is then read and processed for the summary. This buffer has a fixed size per-CPU (see /sys/kernel/debug/tracing/buffer_size_kb). If you think events are missing, try increasing that size (the bufsize_kb setting in iolatency). With the default setting (4 Mbytes), I'd expect this to happen around 50k I/O per summary.</p> </dd> 
<dt>count</dt> 
<dd>Number of summaries to print.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Default output, print a summary of block I/O latency every 1 second:</dt> 
<dd># <b>iolatency</b></dd> 
<dt>Include block I/O queue time:</dt> 
<dd><b>iolatency -Q</b></dd> 
<dt>Print 5 x 1 second summaries:</dt> 
<dd># <b>iolatency 1 5</b></dd> 
<dt>Trace reads only:</dt> 
<dd># <b>iolatency -i '*R*'</b></dd> 
<dt>Trace I/O issued to device 202,1 only:</dt> 
<dd># <b>iolatency -d 202,1</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>&gt;=(ms)</dt> 
<dd>Latency was greater than or equal-to this value, in milliseconds.</dd> 
<dt>&lt;(ms)</dt> 
<dd>Latency was less than this value, in milliseconds.</dd> 
<dt>I/O</dt> 
<dd>Number of block device I/O in this latency range, during the interval.</dd> 
<dt>Distribution</dt> 
<dd>ASCII histogram representation of the I/O column.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Block device I/O issue and completion events are traced and buffered in-kernel, then processed and summarized in user space. There may be measurable overhead with this approach, relative to the block device IOPS.</p>
<p>The overhead may be acceptable in many situations. If it isn't, this tool can be reimplemented in C, or using a different tracer (eg, perf_events, SystemTap, ktap.)</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection.</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>iosnoop(8), <a href="/docs/linux/man/1-iostat/">iostat</a>(1)</p>
