---
title: "stackcount-bpfcc(8)"
name: "stackcount-bpfcc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-stackcount-bpfcc/"
description: "stackcount – Count function calls and their stack traces. Uses Linux eBPF/bcc."
---

<p>stackcount – Count function calls and their stack traces. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>stackcount [-h] [-p PID] [-c CPU] [-i INTERVAL] [-D DURATION] [-T]
[-r] [-s] [-P] [-K] [-U] [-v] [-d] [-f] [--debug] pattern</code></pre><h2>DESCRIPTION</h2>
<p>stackcount traces functions and frequency counts them with their entire stack trace, kernel stack and user stack, summarized in-kernel for efficiency. This allows higher frequency events to be studied. The output consists of unique stack traces, and their occurrence counts. In addition to kernel and user functions, kernel tracepoints and USDT tracepoint are also supported.</p>
<p>The pattern is a string with optional '*' wildcards, similar to file globbing. If you'd prefer to use regular expressions, use the -r option.</p>
<p>This tool only works on Linux 4.6+. Stack traces are obtained using the new `BPF_STACK_TRACE` APIs. For kernels older than 4.6, see the version under tools/old.</p>
 <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-r</dt> 
<dd>Allow regular expressions for the search pattern. The default allows &quot;*&quot; wildcards only.</dd> 
<dt>-s</dt> 
<dd>Show address offsets.</dd> 
<dt>-P</dt> 
<dd>Display stacks separately for each process.</dd> 
<dt>-K</dt> 
<dd>Show kernel stack only.</dd> 
<dt>-U</dt> 
<dd>Show user stack only.</dd> 
<dt>-T</dt> 
<dd>Include a timestamp with interval output.</dd> 
<dt>-v</dt> 
<dd>Show raw addresses.</dd> 
<dt>-d</dt> 
<dd>Print a delimiter (&quot;--&quot;) in-between the kernel and user stacks.</dd> 
<dt>--debug</dt> 
<dd>Print the source of the BPF program when loading it (for debugging purposes).</dd> 
<dt>-i interval</dt> 
<dd>Summary interval, in seconds.</dd> 
<dt>-D duration</dt> 
<dd>Total duration of trace, in seconds. -f Folded output format.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd> 
<dt>-c CPU</dt> 
<dd>Trace this CPU only (filtered in-kernel).</dd> 
<dt>pattern</dt> 
<dd>A function name, or a search pattern. Can include wildcards (&quot;*&quot;). If the -r option is used, can include regular expressions.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Count kernel and user stack traces for submit_bio():</dt> 
<dd># <b>stackcount submit_bio</b></dd> 
<dt>Count stacks with a delimiter for submit_bio():</dt> 
<dd># <b>stackcount -d submit_bio</b></dd> 
<dt>Count kernel stack trace only for submit_bio():</dt> 
<dd># <b>stackcount -K submit_bio</b></dd> 
<dt>Count user stack trace only for submit_bio():</dt> 
<dd># <b>stackcount -U submit_bio</b></dd> 
<dt>Count stack traces for ip_output():</dt> 
<dd># <b>stackcount ip_output</b></dd> 
<dt>Show symbol offsets:</dt> 
<dd># <b>stackcount -s ip_output</b></dd> 
<dt>Show offsets and raw addresses (verbose):</dt> 
<dd># <b>stackcount -sv ip_output</b></dd> 
<dt>Count stacks for kernel functions matching tcp_send*:</dt> 
<dd># <b>stackcount 'tcp_send*'</b></dd> 
<dt>Same as previous, but using regular expressions:</dt> 
<dd># <b>stackcount -r '^tcp_send.*'</b></dd> 
<dt>Output every 5 seconds, with timestamps:</dt> 
<dd># <b>stackcount -Ti 5 ip_output</b></dd> 
<dt>Only count stacks when PID 185 is on-CPU:</dt> 
<dd># <b>stackcount -p 185 ip_output</b></dd> 
<dt>Only count stacks for CPU 1:</dt> 
<dd># <b>stackcount -c 1 put_prev_entity</b></dd> 
<dt>Count user stacks for dynamic heap allocations with malloc in PID 185:</dt> 
<dd># <b>stackcount -p 185 c:malloc</b></dd> 
<dt>Count user stacks for thread creation (USDT tracepoint) in PID 185:</dt> 
<dd># <b>stackcount -p 185 u:pthread:pthread_create</b></dd> 
<dt>Count stacks for context switch events using a kernel tracepoint:</dt> 
<dd># <b>stackcount t:sched:sched_switch</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>This summarizes unique stack traces in-kernel for efficiency, allowing it to trace a higher rate of function calls than methods that post-process in user space. The stack trace data is only copied to user space when the output is printed, which usually only happens once. The stack walking also happens in an optimized code path in the kernel thanks to the new BPF_STACK_TRACE table APIs, which should be more efficient than the manual walker in the eBPF tracer which older versions of this script used. With this in mind, call rates of &lt; 10,000/sec would incur negligible overhead. Test before production use. You can also use funccount to get a handle on function call rates first.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg, Sasha Goldshtein</p> <h2>SEE ALSO</h2>
<p>stacksnoop(8), funccount(8)</p>
