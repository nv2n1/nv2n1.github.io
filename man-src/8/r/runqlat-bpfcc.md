---
title: "runqlat-bpfcc(8)"
name: "runqlat-bpfcc"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runqlat-bpfcc/"
description: "runqlat – Run queue (scheduler) latency as a histogram."
---

<p>runqlat – Run queue (scheduler) latency as a histogram.</p> <h2>SYNOPSIS</h2>
<pre><code>runqlat [-h] [-T] [-m] [-P] [--pidnss] [-L] [-p PID] [interval] [count]</code></pre><h2>DESCRIPTION</h2>
<p>This measures the time a task spends waiting on a run queue (or equivalent scheduler data structure) for a turn on-CPU, and shows this time as a histogram. This time should be small, but a task may need to wait its turn due to CPU load. The higher the CPU load, the longer a task will generally need to wait its turn.</p>
<p>This tool measures two types of run queue latency:</p>
<p>1. The time from a task being enqueued on a run queue to its context switch and execution. This traces ttwu_do_wakeup(), wake_up_new_task() -&gt; finish_task_switch() with either raw tracepoints (if supported) or kprobes and instruments the run queue latency after a voluntary context switch.</p>
<p>2. The time from when a task was involuntary context switched and still in the runnable state, to when it next executed. This is instrumented from finish_task_switch() alone.</p>
<p>This tool uses in-kernel eBPF maps for storing timestamps and the histogram, for efficiency. Despite this, the overhead of this tool may become significant for some workloads: see the OVERHEAD section.</p>
<p>This works by tracing various kernel scheduler functions using dynamic tracing, and will need updating to match any changes to these functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-T</dt> 
<dd>Include timestamps on output.</dd> 
<dt>-m</dt> 
<dd>Output histogram in milliseconds.</dd> 
<dt>-P</dt> 
<dd>Print a histogram for each PID.</dd> 
<dt>--pidnss</dt> 
<dd>Print a histogram for each PID namespace (short for PID namespaces). For container analysis.</dd> 
<dt>-L</dt> 
<dd>Print a histogram for each thread ID.</dd> 
<dt>-p PID</dt> 
<dd>Only show this PID (filtered in kernel for efficiency).</dd> 
<dt>interval</dt> 
<dd>Output interval, in seconds.</dd> 
<dt>count</dt> 
<dd>Number of outputs.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Summarize run queue latency as a histogram:</dt> 
<dd># <b>runqlat</b></dd> 
<dt>Print 1 second summaries, 10 times:</dt> 
<dd># <b>runqlat 1 10</b></dd> 
<dt>Print 1 second summaries, using milliseconds as units for the histogram, and include timestamps on output:</dt> 
<dd># <b>runqlat -mT 1</b></dd> 
<dt>Trace PID 186 only, 1 second summaries:</dt> 
<dd># <b>runqlat -P 185 1</b></dd>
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
<p>This traces scheduler functions, which can become very frequent. While eBPF has very low overhead, and this tool uses in-kernel maps for efficiency, the frequency of scheduler events for some workloads may be high enough that the overhead of this tool becomes significant. Measure in a lab environment to quantify the overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>runqlen(8), runqslower(8), <a href="/docs/linux/man/1-pidstat/">pidstat</a>(1)</p>
