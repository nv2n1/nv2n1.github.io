---
title: "runqslower-bpfcc(8)"
name: "runqslower-bpfcc"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runqslower-bpfcc/"
description: "runqslower – Trace long process scheduling delays."
---

<p>runqslower – Trace long process scheduling delays.</p> <h2>SYNOPSIS</h2>
<pre><code>runqslower [-p PID] [-t TID] [-P] [min_us]</code></pre><h2>DESCRIPTION</h2>
<p>This measures the time a task spends waiting on a run queue (or equivalent scheduler data structure) for a turn on-CPU, and shows occurrences of time exceeding passed threshold. This time should be small, but a task may need to wait its turn due to CPU load. The higher the CPU load, the longer a task will generally need to wait its turn.</p>
<p>This tool measures two types of run queue latency:</p>
<p>1. The time from a task being enqueued on a run queue to its context switch and execution. This traces ttwu_do_wakeup(), wake_up_new_task() -&gt; finish_task_switch() with either raw tracepoints (if supported) or kprobes and instruments the run queue latency after a voluntary context switch.</p>
<p>2. The time from when a task was involuntary context switched and still in the runnable state, to when it next executed. This is instrumented from finish_task_switch() alone.</p>
<p>The overhead of this tool may become significant for some workloads: see the OVERHEAD section.</p>
<p>This works by tracing various kernel scheduler functions using dynamic tracing, and will need updating to match any changes to these functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Only show this PID (filtered in kernel for efficiency).</dd> 
<dt>-t TID</dt> 
<dd>Only show this TID (filtered in kernel for efficiency).</dd> 
<dt>min_us</dt> 
<dd>Minimum scheduling delay in microseconds to output.</dd> 
<dt>-P</dt> 
<dd>Also show previous task comm and TID.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Show scheduling delays longer than 10ms:</dt> 
<dd># <b>runqslower</b></dd> 
<dt>Show scheduling delays longer than 1ms for process with PID 123:</dt> 
<dd># <b>runqslower -p 123 1000</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of when scheduling event occurred.</dd> 
<dt>COMM</dt> 
<dd>Process name.</dd> 
<dt>PID</dt> 
<dd>Process ID.</dd> 
<dt>LAT(us)</dt> 
<dd>Scheduling latency from time when task was ready to run to the time it was assigned to a CPU to run.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces scheduler functions, which can become very frequent. While eBPF has very low overhead, and this tool uses in-kernel maps for efficiency, the frequency of scheduler events for some workloads may be high enough that the overhead of this tool becomes significant. Measure in a lab environment to quantify the overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Ivan Babrou, original BCC Python version Andrii Nakryiko, CO-RE version</p> <h2>SEE ALSO</h2>
<p>runqlen(8), runqlat(8), <a href="/docs/linux/man/1-pidstat/">pidstat</a>(1)</p>
