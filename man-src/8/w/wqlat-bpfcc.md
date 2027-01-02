---
title: "wqlat-bpfcc(8)"
name: "wqlat-bpfcc"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wqlat-bpfcc/"
description: "wqlat – Summarize kernel workqueue latency as a histogram."
---

<p>wqlat – Summarize kernel workqueue latency as a histogram.</p> <h2>SYNOPSIS</h2>
<pre><code>wqlat [-h] [-T] [-N] [-W] [-w WQNAME] [interval [count]]</code></pre><h2>DESCRIPTION</h2>
<p>wqlat traces work's waiting on workqueue, and records the distribution of work's queuing latency (time). This is printed as a histogram either on Ctrl-C, or after a given interval in seconds.</p>
<p>This tool uses in-kernel eBPF maps for storing timestamps and the histogram, for efficiency.</p>
<p>This tool uses the workqueue:workqueue_queue_work and workqueue:workqueue_execute_start kernel tracepoints, which is a stable tracing mechanism. Please note BPF programs can attach to tracepoints from Linux 4.7 only, so this tools can only support kernel 4.7 or later version.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<p>-h Print usage message.</p>
<dl> 
<dt>-T</dt> 
<dd>Include timestamps on output.</dd> 
<dt>-N</dt> 
<dd>Output histogram in nanoseconds.</dd> 
<dt>-W</dt> 
<dd>Print a histogram per workqueue.</dd> 
<dt>-w WQNAME</dt> 
<dd>Trace this workqueue only</dd> 
<dt>interval</dt> 
<dd>Output interval, in seconds.</dd> 
<dt>count</dt> 
<dd>Number of outputs.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Summarize kernel workqueue latency as a histogram:</dt> 
<dd># <b>wqlat</b></dd> 
<dt>Print 1 second summaries, 10 times:</dt> 
<dd># <b>wqlat 1 10</b></dd> 
<dt>Print 1 second summaries, using nanoseconds as units for the histogram, and</dt> 
<dd>include timestamps on output: # <b>wqlat -NT 1</b></dd> 
<dt>Print 1 second summaries, 10 times per workqueue:</dt> 
<dd># <b>wqlat -W 1 10</b></dd> 
<dt>Print 1 second summaries for workqueue nvmet_tcp_wq:</dt> 
<dd># <b>wqlat -w nvmet_tcp_wq 1</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>usecs</dt> 
<dd>Microsecond range</dd> 
<dt>nsecs</dt> 
<dd>Nanosecond range</dd> 
<dt>count</dt> 
<dd>How many works into this range</dd> 
<dt>distribution</dt> 
<dd>An ASCII bar chart to visualize the distribution (count column)</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces kernel functions and maintains in-kernel timestamps and a histogram, which are asynchronously copied to user-space. This method is very efficient, and the overhead for most workqueue scheduling rates (&lt; 100k) should be negligible.If you have a higher workqueue scheduling, please test and quantify the overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Ping Gan</p> <h2>SEE ALSO</h2>
<p>biolatency</p>
