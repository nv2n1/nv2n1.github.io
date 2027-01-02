---
title: "profile-bpfcc(8)"
name: "profile-bpfcc"
section: "8"
letter: "p"
url: "/docs/linux/man/8-profile-bpfcc/"
description: "profile – Profile CPU usage by sampling stack traces. Uses Linux eBPF/bcc."
---

<p>profile – Profile CPU usage by sampling stack traces. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>profile [-adfh] [-p PID | -L TID] [-U | -K] [-F FREQUENCY | -c COUNT] [--stack-storage-size COUNT] [-C CPU] [--cgroupmap CGROUPMAP] [--mntnsmap MAPPATH] [duration]</code></pre><h2>DESCRIPTION</h2>
<p>This is a CPU profiler. It works by taking samples of stack traces at timed intervals. It will help you understand and quantify CPU usage: which code is executing, and by how much, including both user-level and kernel code.</p>
<p>By default this samples at 49 Hertz (samples per second), across all CPUs. This frequency can be tuned using a command line option. The reason for 49, and not 50, is to avoid lock-step sampling.</p>
<p>This is also an efficient profiler, as stack traces are frequency counted in kernel context, rather than passing each stack to user space for frequency counting there. Only the unique stacks and counts are passed to user space at the end of the profile, greatly reducing the kernel&lt;-&gt;user transfer.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p>
<p>This also requires Linux 4.9+ (BPF_PROG_TYPE_PERF_EVENT support). See tools/old for an older version that may work on Linux 4.6 - 4.8.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Trace process with one or more comma separated PIDs only (filtered in-kernel).</dd> 
<dt>-L TID</dt> 
<dd>Trace thread with one or more comma separated TIDs only (filtered in-kernel).</dd> 
<dt>-F frequency</dt> 
<dd>Frequency to sample stacks.</dd> 
<dt>-c count</dt> 
<dd>Sample stacks every one in this many events.</dd> 
<dt>-f</dt> 
<dd>Print output in folded stack format.</dd> 
<dt>-d</dt> 
<dd>Include an output delimiter between kernel and user stacks (either &quot;--&quot;, or, in folded mode, &quot;-&quot;).</dd> 
<dt>-U</dt> 
<dd>Show stacks from user space only (no kernel space stacks).</dd> 
<dt>-K</dt> 
<dd>Show stacks from kernel space only (no user space stacks).</dd> 
<dt>-I</dt> 
<dd>Include CPU idle stacks (by default these are excluded).</dd> 
<dt>--stack-storage-size COUNT</dt> 
<dd>The maximum number of unique stack traces that the kernel will count (default 16384). If the sampled count exceeds this, a warning will be printed.</dd> 
<dt>-C cpu</dt> 
<dd>Collect stacks only from specified cpu.</dd> 
<dt>--cgroupmap MAPPATH</dt> 
<dd>Profile cgroups in this BPF map only (filtered in-kernel).</dd> 
<dt>duration</dt> 
<dd>Duration to trace, in seconds.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Profile (sample) stack traces system-wide at 49 Hertz (samples per second) until Ctrl-C:</dt> 
<dd># <b>profile</b></dd> 
<dt>Profile for 5 seconds only:</dt> 
<dd># <b>profile 5</b></dd> 
<dt>Profile at 99 Hertz for 5 seconds only:</dt> 
<dd># <b>profile -F 99 5</b></dd> 
<dt>Profile 1 in a million events for 5 seconds only:</dt> 
<dd># <b>profile -c 1000000 5</b></dd> 
<dt>Profile process with PID 181 only:</dt> 
<dd># <b>profile -p 181</b></dd> 
<dt>Profile thread with TID 181 only:</dt> 
<dd># <b>profile -L 181</b></dd> 
<dt>Profile for 5 seconds and output in folded stack format (suitable as input for flame graphs), including a delimiter between kernel and user stacks:</dt> 
<dd># <b>profile -df 5</b></dd> 
<dt>Profile kernel stacks only:</dt> 
<dd># <b>profile -K</b></dd> 
<dt>Profile a set of cgroups only (see special_filtering.md from bcc sources for more details):</dt> 
<dd># <b>profile --cgroupmap /sys/fs/bpf/test01</b></dd>
</dl> <h2>DEBUGGING</h2>
<p>See &quot;[unknown]&quot; frames with bogus addresses? This can happen for different reasons. Your best approach is to get Linux perf to work first, and then to try this tool. Eg, &quot;perf record -F 49 -a -g -- sleep 1; perf script&quot;, and to check for unknown frames there.</p>
<p>The most common reason for &quot;[unknown]&quot; frames is that the target software has not been compiled with frame pointers, and so we can't use that simple method for walking the stack. The fix in that case is to use software that does have frame pointers, eg, gcc -fno-omit-frame-pointer, or Java's -XX:+PreserveFramePointer.</p>
<p>Another reason for &quot;[unknown]&quot; frames is JIT compilers, which don't use a traditional symbol table. The fix in that case is to populate a /tmp/perf-PID.map file with the symbols, which this tool should read. How you do this depends on the runtime (Java, Node.js).</p>
<p>If you seem to have unrelated samples in the output, check for other sampling or tracing tools that may be running. The current version of this tool can include their events if profiling happened concurrently. Those samples may be filtered in a future version.</p> <h2>OVERHEAD</h2>
<p>This is an efficient profiler, as stack traces are frequency counted in kernel context, and only the unique stacks and their counts are passed to user space. Contrast this with the current &quot;perf record -F 99 -a&quot; method of profiling, which writes each sample to user space (via a ring buffer), and then to the file system (perf.data), which must be post-processed.</p>
<p>This uses perf_event_open to setup a timer which is instrumented by BPF, and for efficiency it does not initialize the perf ring buffer, so the redundant perf samples are not collected.</p>
<p>It's expected that the overhead while sampling at 49 Hertz (the default), across all CPUs, should be negligible. If you increase the sample rate, the overhead might begin to be measurable.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>offcputime(8)</p>
