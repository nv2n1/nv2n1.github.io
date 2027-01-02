---
title: "wakeuptime-bpfcc(8)"
name: "wakeuptime-bpfcc"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wakeuptime-bpfcc/"
description: "wakeuptime – Summarize sleep to wakeup time by waker kernel stack. Uses Linux eBPF/bcc."
---

<p>wakeuptime – Summarize sleep to wakeup time by waker kernel stack. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>wakeuptime [-h] [-u] [-p PID] [-v] [-f] [--stack-storage-size STACK_STORAGE_SIZE] [-m MIN_BLOCK_TIME] [-M MAX_BLOCK_TIME] [duration]</code></pre><h2>DESCRIPTION</h2>
<p>This program shows the kernel stack traces for threads that woke up other blocked threads, along with the process names of the waker and target, along with a sum of the time that the target was blocked: the &quot;blocked time&quot;. It works by tracing when threads block and when they were then woken up, and measuring the time delta. This time measurement will be very similar to off-CPU time, however, off-CPU time may include a little extra time spent waiting on a run queue to be scheduled. The stack traces, process names, and time spent blocked is summarized in the kernel using an eBPF map for efficiency.</p>
<p>The output summary will help you identify reasons why threads were blocking by showing who woke them up, along with the time they were blocked. This spans all types of blocking activity: disk I/O, network I/O, locks, page faults, involuntary context switches, etc.</p>
<p>This can be used in conjunction with offcputime, which shows the stack trace of the blocked thread. wakeuptime shows the stack trace of the waker thread.</p>
<p>See http://www.brendangregg.com/FlameGraphs/offcpuflamegraphs.html</p>
<p>This tool only works on Linux 4.6+. It uses the new `BPF_STACK_TRACE` table APIs to generate the in-kernel stack traces.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-f</dt> 
<dd>Print output in folded stack format.</dd> 
<dt>-u</dt> 
<dd>Only trace user threads (not kernel threads).</dd> 
<dt>-v</dt> 
<dd>Show raw addresses (for non-folded format).</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd> 
<dt>--stack-storage-size STACK_STORAGE_SIZE</dt> 
<dd>Change the number of unique stack traces that can be stored and displayed.</dd> 
<dt>duration</dt> 
<dd>Duration to trace, in seconds.</dd> 
<dt>-m MIN_BLOCK_TIME</dt> 
<dd>The amount of time in microseconds over which we store traces (default 1)</dd> 
<dt>-M MAX_BLOCK_TIME</dt> 
<dd>The amount of time in microseconds under which we store traces (default U64_MAX)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all thread blocking events, and summarize (in-kernel) by kernel stack trace and total blocked time:</dt> 
<dd># <b>wakeuptime</b></dd> 
<dt>Trace user-mode target threads only:</dt> 
<dd># <b>wakeuptime -u</b></dd> 
<dt>Trace for 5 seconds only:</dt> 
<dd># <b>wakeuptime 5</b></dd> 
<dt>Trace for 5 seconds, and emit output in folded stack format (suitable for flame graphs):</dt> 
<dd># <b>wakeuptime -f 5</b></dd> 
<dt>Trace PID 185 only:</dt> 
<dd># <b>wakeuptime -p 185</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>This summarizes unique stack traces in-kernel for efficiency, allowing it to trace a higher rate of events than methods that post-process in user space. The stack trace and time data is only copied to user space once, when the output is printed. While these techniques greatly lower overhead, scheduler events are still a high frequency event, as they can exceed 1 million events per second, and so caution should still be used. Test before production use.</p>
<p>If the overhead is still a problem, take a look at the min block option. If your aim is to chase down longer blocking events, then this could be increased to filter shorter blocking events, further lowering overhead.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>offcputime(8), stackcount(8)</p>
