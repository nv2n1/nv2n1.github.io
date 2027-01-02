---
title: "offwaketime-bpfcc(8)"
name: "offwaketime-bpfcc"
section: "8"
letter: "o"
url: "/docs/linux/man/8-offwaketime-bpfcc/"
description: "offwaketime – Summarize blocked time by off-CPU stack + waker stack. Uses Linux eBPF/bcc."
---

<p>offwaketime – Summarize blocked time by off-CPU stack + waker stack. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>offwaketime [-h] [-p PID | -t TID | -u | -k] [-U | -K] [-d] [-f] [--stack-storage-size STACK_STORAGE_SIZE] [-m MIN_BLOCK_TIME] [-M MAX_BLOCK_TIME] [--state STATE] [duration]</code></pre><h2>DESCRIPTION</h2>
<p>This program shows kernel stack traces and task names that were blocked and &quot;off-CPU&quot;, along with the stack traces and task names for the threads that woke them, and the total elapsed time from when they blocked to when they were woken up. This combines the summaries from both the offcputime and wakeuptime tools. The time measurement will be very similar to off-CPU time, however, off-CPU time may include a little extra time spent waiting on a run queue to be scheduled. The combined stacks, task names, and total time is summarized in kernel context for efficiency, using an eBPF map.</p>
<p>The output summary will further help you identify reasons why threads were blocking, and quantify the time from when they were blocked to woken up. This spans all types of blocking activity: disk I/O, network I/O, locks, page faults, swapping, sleeping, involuntary context switches, etc.</p>
<p>This is complementary to CPU profiling (e.g., CPU flame graphs) which shows the time spent on-CPU. This shows the time spent blocked off-CPU, and the output, especially the -f format, can be used to generate an &quot;off-wake time flame graph&quot;.</p>
<p>See http://www.brendangregg.com/FlameGraphs/offcpuflamegraphs.html</p>
 <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-f</dt> 
<dd>Print output in folded stack format.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel). Can be a comma separated list of PIDS.</dd> 
<dt>-t TID</dt> 
<dd>Trace this thread ID only (filtered in-kernel). Can be a comma separated list of TIDS.</dd> 
<dt>-u</dt> 
<dd>Only trace user threads (no kernel threads).</dd> 
<dt>-k</dt> 
<dd>Only trace kernel threads (no user threads).</dd> 
<dt>-U</dt> 
<dd>Show stacks from user space only (no kernel space stacks).</dd> 
<dt>-K</dt> 
<dd>Show stacks from kernel space only (no user space stacks).</dd> 
<dt>-d, --delimited</dt> 
<dd>insert delimiter between kernel/user stacks</dd> 
<dt>--stack-storage-size STACK_STORAGE_SIZE</dt> 
<dd>Change the number of unique stack traces that can be stored and displayed.</dd> 
<dt>duration</dt> 
<dd>Duration to trace, in seconds.</dd> 
<dt>-m MIN_BLOCK_TIME</dt> 
<dd>The amount of time in microseconds over which we store traces (default 1)</dd> 
<dt>-M MAX_BLOCK_TIME</dt> 
<dd>The amount of time in microseconds under which we store traces (default U64_MAX)</dd> 
<dt>--state</dt> 
<dd>Filter on this thread state bitmask (eg, 2 == TASK_UNINTERRUPTIBLE). See include/linux/sched.h for states.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all thread blocking events, and summarize (in-kernel) by user and kernel off-CPU stack trace, waker stack traces, task names, and total blocked time:</dt> 
<dd># <b>offwaketime</b></dd> 
<dt>Trace for 5 seconds only:</dt> 
<dd># <b>offwaketime 5</b></dd> 
<dt>Trace for 5 seconds, and emit output in folded stack format (suitable for flame graphs), user-mode threads only:</dt> 
<dd># <b>offwaketime -fu 5</b></dd> 
<dt>Trace PID 185 only:</dt> 
<dd># <b>offwaketime -p 185</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>This summarizes unique stack trace pairs in-kernel for efficiency, allowing it to trace a higher rate of events than methods that post-process in user space. The stack trace and time data is only copied to user space once, when the output is printed. While these techniques greatly lower overhead, scheduler events are still a high frequency event, as they can exceed 1 million events per second, and so caution should still be used. Test before production use.</p>
<p>If the overhead is still a problem, take a look at the min block option. If your aim is to chase down longer blocking events, then this could be increased to filter shorter blocking events, further lowering overhead.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>offcputime(8), wakeuptime(8)</p>
