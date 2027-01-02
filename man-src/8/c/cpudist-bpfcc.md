---
title: "cpudist-bpfcc(8)"
name: "cpudist-bpfcc"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cpudist-bpfcc/"
description: "cpudist – On- and off-CPU task time as a histogram."
---

<p>cpudist – On- and off-CPU task time as a histogram.</p> <h2>SYNOPSIS</h2>
<pre><code>cpudist [-h] [-O] [-T] [-m] [-P] [-L] [-p PID] [-I] [-e] [interval] [count]</code></pre><h2>DESCRIPTION</h2>
<p>This measures the time a task spends on the CPU before being descheduled, and shows the times as a histogram. Tasks that spend a very short time on the CPU can be indicative of excessive context-switches and poor workload distribution, and possibly point to a shared source of contention that keeps tasks switching in and out as it becomes available (such as a mutex).</p>
<p>Similarly, the tool can also measure the time a task spends off-CPU before it is scheduled again. This can be helpful in identifying long blocking and I/O operations, or alternatively very short descheduling times due to short-lived locks or timers.</p>
<p>By default CPU idle time are excluded by simply excluding PID 0.</p>
<p>This tool uses in-kernel eBPF maps for storing timestamps and the histogram, for efficiency. Despite this, the overhead of this tool may become significant for some workloads: see the OVERHEAD section.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-O</dt> 
<dd>Measure off-CPU time instead of on-CPU time.</dd> 
<dt>-T</dt> 
<dd>Include timestamps on output.</dd> 
<dt>-m</dt> 
<dd>Output histogram in milliseconds.</dd> 
<dt>-P</dt> 
<dd>Print a histogram for each PID (tgid from the kernel's perspective).</dd> 
<dt>-L</dt> 
<dd>Print a histogram for each TID (pid from the kernel's perspective).</dd> 
<dt>-p PID</dt> 
<dd>Only show this PID (filtered in kernel for efficiency).</dd> 
<dt>-I</dt> 
<dd>Include CPU idle time (by default these are excluded).</dd> 
<dt>-e</dt> 
<dd>Show extension summary (average/total/count).</dd> 
<dt>interval</dt> 
<dd>Output interval, in seconds.</dd> 
<dt>count</dt> 
<dd>Number of outputs.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Summarize task on-CPU time as a histogram:</dt> 
<dd># <b>cpudist</b></dd> 
<dt>Summarize task off-CPU time as a histogram:</dt> 
<dd># <b>cpudist -O</b></dd> 
<dt>Print 1 second summaries, 10 times:</dt> 
<dd># <b>cpudist 1 10</b></dd> 
<dt>Print 1 second summaries, using milliseconds as units for the histogram, and include timestamps on output:</dt> 
<dd># <b>cpudist -mT 1</b></dd> 
<dt>Trace PID 185 only, 1 second summaries:</dt> 
<dd># <b>cpudist -p 185 1</b></dd> 
<dt>Include CPU idle time:</dt> 
<dd># <b>cpudist -I</b></dd> 
<dt>Also show extension summary:</dt> 
<dd># <b>cpudist -e</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>usecs</dt> 
<dd>Microsecond range</dd> 
<dt>msecs</dt> 
<dd>Millisecond range</dd> 
<dt>count</dt> 
<dd>How many times a task event fell into this range</dd> 
<dt>distribution</dt> 
<dd>An ASCII bar chart to visualize the distribution (count column)</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces scheduler tracepoints, which can become very frequent. While eBPF has very low overhead, and this tool uses in-kernel maps for efficiency, the frequency of scheduler events for some workloads may be high enough that the overhead of this tool becomes significant. Measure in a lab environment to quantify the overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _example.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein, Rocky Xing</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pidstat/">pidstat</a>(1), runqlat(8)</p>
