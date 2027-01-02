---
title: "uprobe-perf(8)"
name: "uprobe-perf"
section: "8"
letter: "u"
url: "/docs/linux/man/8-uprobe-perf/"
description: "uprobe – trace a given uprobe definition. User-level dynamic tracing. Uses Linux ftrace. EXPERIMENTAL."
---

<p>uprobe – trace a given uprobe definition. User-level dynamic tracing. Uses Linux ftrace. EXPERIMENTAL.</p> <h2>SYNOPSIS</h2>
<pre><code>uprobe [-FhHsv] [-d secs] [-p PID] [-L TID] {-l target | uprobe_definition [filter]}</code></pre><h2>DESCRIPTION</h2>
<p>This will create, trace, then destroy a given uprobe definition. See Documentation/trace/uprobetracer.txt in the Linux kernel source for the syntax of a uprobe definition, and &quot;uprobe -h&quot; for examples. With this tool, the probe alias is optional (it will default to something meaningful).</p>
<p>WARNING: This uses dynamic tracing of user-level functions, using some relatively new kernel code. I have seen this cause target processes to fail, either entering endless spin loops or crashing on illegal instructions. I believe newer kernels (post 4.0) are relatively safer, but use caution. Test in a lab environment, and know what you are doing, before use. Also consider other (more developed) user-level tracers (perf_events, LTTng, etc.).</p>
<p>Use extreme caution with the raw address mode: eg, &quot;p:libc:0xbf130&quot;. uprobe does not check for instruction alignment, so tracing the wrong address (eg, mid-way through a multi-byte instruction) will corrupt the target's memory. Other tracers (eg, perf_events with debuginfo) check alignment.</p>
<p>Also beware of widespread tracing that interferes with the operation of the system, eg, tracing libc:malloc, which by-default will trace _all_ processes.</p>
<p>I wrote this because I kept testing different custom uprobes at the command line, and wanted a way to automate the steps. For generic user-level tracing, use perf_events directly.</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>REQUIREMENTS: FTRACE and UPROBE CONFIG, which you may already have on recent kernel versions, <a href="/docs/linux/man/1-file/">file</a>(1), <a href="/docs/linux/man/8-ldconfig/">ldconfig</a>(8), <a href="/docs/linux/man/1-objdump/">objdump</a>(1), and some version of awk. Also, currently only executes on Linux 4.0+ (see WARNING) unless -F is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-F</dt> 
<dd>Force. Trace despite kernel version warnings. Use on older kernels may expose you to (since fixed) bugs, which can lock up or crash target processes, which could also lock up the entire system. Test in a lab environment before use, and consider other more developed user-level tracers (perf_events, LTTng, etc.).</dd> 
<dt>-d seconds</dt> 
<dd>Set the duration of tracing, in seconds. Trace output will be buffered and printed at the end. This also reduces overheads by buffering in-kernel, instead of printing events as they occur. <p>The ftrace buffer has a fixed size per-CPU (see /sys/kernel/debug/tracing/buffer_size_kb). If you think events are missing, try increasing that size.</p> </dd> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-H</dt> 
<dd>Print column headers.</dd> 
<dt>-s</dt> 
<dd>Print user-level stack traces after each event. These are currently printed in hex, and need post-processing to see user-level symbols (eg, addr2line; I should automate that).</dd> 
<dt>-v</dt> 
<dd>Show the uprobe format file only (do not trace), identifying possible variables for use in a custom filter.</dd> 
<dt>-p PID</dt> 
<dd>Only trace user-level functions when this process ID is on-CPU.</dd> 
<dt>-L TID</dt> 
<dd>Only trace user-level functions when this thread ID is on-CPU.</dd> 
<dt>uprobe_definition</dt> 
<dd>A full uprobe definition, as documented by Documentation/trace/uprobetracer.txt in the Linux kernel source. Note that the probe alias name is optional with uprobe(8), and if not specified, it will default to something meaningful. See the EXAMPLES section.</dd> 
<dt>filter</dt> 
<dd>An ftrace filter definition.</dd>
</dl> <h2>EXAMPLES</h2>
<p>These examples may need modification to match your target software function names and platform's register usage. If using platform specific registers becomes too painful in practice, consider a debuginfo-based tracer, which can trace variables names instead (eg, perf_events).</p>
<dl> 
<dt>trace readline() calls in all running &quot;bash&quot; executables:</dt> 
<dd># <b>uprobe p:bash:readline</b></dd> 
<dt>trace readline() with explicit executable path:</dt> 
<dd># <b>uprobe p:/bin/bash:readline</b></dd> 
<dt>trace the return of readline() with return value as a string:</dt> 
<dd># <b>uprobe 'r:bash:readline +0($retval):string'</b></dd> 
<dt>trace sleep() calls in all running libc shared libraries:</dt> 
<dd># <b>uprobe p:libc:sleep</b></dd> 
<dt>trace sleep() with register %di (x86):</dt> 
<dd># <b>uprobe 'p:libc:sleep %di'</b></dd> 
<dt>trace this address (use caution: must be instruction aligned):</dt> 
<dd># <b>uprobe p:libc:0xbf130</b></dd> 
<dt>trace gettimeofday() for PID 1182 only:</dt> 
<dd># <b>uprobe -p 1182 p:libc:gettimeofday</b></dd> 
<dt>trace the return of fopen() only when it returns NULL:</dt> 
<dd># <b>uprobe 'r:libc:fopen file=$retval' 'file == 0'</b></dd>
</dl> <h2>FIELDS</h2>
<p>The output format depends on the kernel version, and headings can be printed using -H. The format is the same as the ftrace function trace format, described in the kernel source under Documentation/trace/ftrace.txt.</p>
<p>Typical fields are:</p>
<dl> 
<dt>TASK-PID</dt> 
<dd>The process name (which could include dashes), a dash, and the process ID.</dd> 
<dt>CPU#</dt> 
<dd>The CPU ID, in brackets.</dd> 
<dt>||||</dt> 
<dd>Kernel state flags. For example, on Linux 3.16 these are for irqs-off, need-resched, hardirq/softirq, and preempt-depth.</dd> 
<dt>TIMESTAMP</dt> 
<dd>Time of event, in seconds.</dd> 
<dt>FUNCTION</dt> 
<dd>User-level function name.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This can generate a lot of trace data quickly, depending on the frequency of the traced events. Such data will cause performance overheads. This also works without buffering by default, printing function events as they happen (uses trace_pipe), context switching and consuming CPU to do so. If needed, you can try the &quot;-d secs&quot; option, which buffers events instead, reducing overhead. If you think the buffer option is losing events, try increasing the buffer size (buffer_size_kb).</p>
<p>If you find a use for uprobe(8) where the overhead is prohibitive, consider the same enabling using perf_events where overhead should be reduced.</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection:</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>kprobe(8)</p>
