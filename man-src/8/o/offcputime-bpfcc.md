---
title: "offcputime-bpfcc(8)"
name: "offcputime-bpfcc"
section: "8"
letter: "o"
url: "/docs/linux/man/8-offcputime-bpfcc/"
description: "offcputime – Summarize off-CPU time by kernel stack trace. Uses Linux eBPF/bcc."
---

<p>offcputime – Summarize off-CPU time by kernel stack trace. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>offcputime [-h] [-p PID | -t TID | -u | -k] [-U | -K] [-d] [-f] [--stack-storage-size STACK_STORAGE_SIZE] [-m MIN_BLOCK_TIME] [-M MAX_BLOCK_TIME] [--state STATE] [duration]</code></pre><h2>DESCRIPTION</h2>
<p>This program shows stack traces and task names that were blocked and &quot;off-CPU&quot;, and the total duration they were not running: their &quot;off-CPU time&quot;. It works by tracing when threads block and when they return to CPU, measuring both the time they were off-CPU and the blocked stack trace and the task name. This data is summarized in the kernel using an eBPF map, and by summing the off-CPU time by unique stack trace and task name.</p>
<p>The output summary will help you identify reasons why threads were blocking, and quantify the time they were off-CPU. This spans all types of blocking activity: disk I/O, network I/O, locks, page faults, involuntary context switches, etc.</p>
<p>This is complementary to CPU profiling (e.g., CPU flame graphs) which shows the time spent on-CPU. This shows the time spent off-CPU, and the output, especially the -f format, can be used to generate an &quot;off-CPU time flame graph&quot;.</p>
<p>See http://www.brendangregg.com/FlameGraphs/offcpuflamegraphs.html</p>
<p>This tool only works on Linux 4.6+. It uses the new `BPF_STACK_TRACE` table APIs to generate the in-kernel stack traces. For kernels older than 4.6, see the version under tools/old.</p>
<p>Note: this tool only traces off-CPU times that began and ended while tracing.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd> 
<dt>-t TID</dt> 
<dd>Trace this thread ID only (filtered in-kernel).</dd> 
<dt>-u</dt> 
<dd>Only trace user threads (no kernel threads).</dd> 
<dt>-k</dt> 
<dd>Only trace kernel threads (no user threads).</dd> 
<dt>-U</dt> 
<dd>Show stacks from user space only (no kernel space stacks).</dd> 
<dt>-K</dt> 
<dd>Show stacks from kernel space only (no user space stacks).</dd> 
<dt>-d</dt> 
<dd>Insert delimiter between kernel/user stacks.</dd> 
<dt>-f</dt> 
<dd>Print output in folded stack format.</dd> 
<dt>--stack-storage-size STACK_STORAGE_SIZE</dt> 
<dd>Change the number of unique stack traces that can be stored and displayed.</dd> 
<dt>-m MIN_BLOCK_TIME</dt> 
<dd>The minimum time in microseconds over which we store traces (default 1)</dd> 
<dt>-M MAX_BLOCK_TIME</dt> 
<dd>The maximum time in microseconds under which we store traces (default U64_MAX)</dd> 
<dt>--state</dt> 
<dd>Filter on this thread state bitmask (eg, 2 == TASK_UNINTERRUPTIBLE). See include/linux/sched.h for states.</dd> 
<dt>duration</dt> 
<dd>Duration to trace, in seconds.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all thread blocking events, and summarize (in-kernel) by kernel stack trace and total off-CPU time:</dt> 
<dd># <b>offcputime</b></dd> 
<dt>Trace for 5 seconds only:</dt> 
<dd># <b>offcputime 5</b></dd> 
<dt>Trace for 5 seconds, and emit output in folded stack format (suitable for flame graphs):</dt> 
<dd># <b>offcputime -f 5</b></dd> 
<dt>Trace PID 185 only:</dt> 
<dd># <b>offcputime -p 185</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>This summarizes unique stack traces in-kernel for efficiency, allowing it to trace a higher rate of events than methods that post-process in user space. The stack trace and time data is only copied to user space once, when the output is printed. While these techniques greatly lower overhead, scheduler events are still a high frequency event, as they can exceed 1 million events per second, and so caution should still be used. Test before production use.</p>
<p>If the overhead is still a problem, take a look at the MINBLOCK_US tunable in the code. If your aim is to chase down longer blocking events, then this could be increased to filter shorter blocking events, further lowering overhead.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>stackcount(8)</p>
