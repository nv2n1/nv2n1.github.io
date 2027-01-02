---
title: "funcslower-bpfcc(8)"
name: "funcslower-bpfcc"
section: "8"
letter: "f"
url: "/docs/linux/man/8-funcslower-bpfcc/"
description: "funcslower – Trace slow kernel or user function calls."
---

<p>funcslower – Trace slow kernel or user function calls.</p> <h2>SYNOPSIS</h2>
<pre><code>funcslower [-hf] [-p PID] [-U | -K] [-m MIN_MS] [-u MIN_US] [-a ARGUMENTS] [-T] [-t] [-v] function [function ...]</code></pre><h2>DESCRIPTION</h2>
<p>This script traces a kernel or user function's entry and return points, and prints a message when the function's latency exceeded the specified threshold. Multiple functions are supported, and you can mix kernel functions with user functions in different libraries.</p>
<p>WARNING: See the OVERHEAD section.</p>
<p>By default, a minimum millisecond threshold of 1 is used. Recursive functions are not supported: only the inner-most recursive invocation will be traced.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<p>-p PID Trace this PID only.</p>
<dl> 
<dt>-m MIN_NS</dt> 
<dd>Minimum duration to trace, in milliseconds. Default is 1 ms.</dd> 
<dt>-u MIN_US</dt> 
<dd>Minimum duration to trace, in microseconds.</dd> 
<dt>-a ARGUMENTS</dt> 
<dd>Print the function's arguments, up to 6.</dd> 
<dt>-T</dt> 
<dd>Print a HH:MM:SS timestamp with each entry.</dd> 
<dt>-t</dt> 
<dd>Print a seconds timestamp with each entry, at microsecond resolution.</dd> 
<dt>-f</dt> 
<dd>Print output in folded stack format.</dd> 
<dt>-U</dt> 
<dd>Show stacks from user space only (no kernel space stacks).</dd> 
<dt>-K</dt> 
<dd>Show stacks from kernel space only (no user space stacks).</dd> 
<dt>-v</dt> 
<dd>Print the resulting BPF program, for debugging purposes.</dd> 
<dt>function</dt> 
<dd>The function to trace -- multiple functions are supported. If a plain function name is provided, the function is assumed to be a kernel function. For user functions, provide the library name and the function name, e.g. bash:readline or c:malloc.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace vfs_write calls slower than 1ms:</dt> 
<dd># <b>funcslower vfs_write</b></dd> 
<dt>Trace open() calls in libc slower than 10us:</dt> 
<dd># <b>funcslower -u 10 c:open</b></dd> 
<dt>Trace both malloc() and free() slower than 10us, in pid 135 only:</dt> 
<dd># <b>funcslower -p 135 -u 10 c:malloc c:free</b></dd> 
<dt>Trace the write syscall and print its first 4 arguments:</dt> 
<dd># <b>funcslower -a 4 SyS_write</b></dd> 
<dt>Trace opens from libc and print the user and kernel stack frames:</dt> 
<dd># <b>funcslower -UK c:open</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the event as a human-readable HH:MM:SS format, or a timestamp in seconds at microsecond-accuracy from the first event seen.</dd> 
<dt>COMM</dt> 
<dd>Process name.</dd> 
<dt>PID</dt> 
<dd>Process ID.</dd> 
<dt>LAT</dt> 
<dd>Latency of the operation in either microseconds (us) or milliseconds (ms).</dd> 
<dt>RVAL</dt> 
<dd>The return value from the function. Often useful for diagnosing a relationship between slow and failed function calls.</dd> 
<dt>FUNC</dt> 
<dd>The function name, followed by its arguments if requested.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Depending on the function(s) being traced, overhead can become severe. For example, tracing a common function like malloc() can slow down a C/C++ program by a factor of 2 or more. On the other hand, tracing a low-frequency event like the SyS_setreuid() function will probably not be as prohibitive, and in fact negligible for functions that are called up to 100-1000 times per second.</p>
<p>You should first use the funclatency and argdist tools for investigation, because they summarize data in-kernel and have a much lower overhead than this tool. To get a general idea of the number of times a particular function is called (and estimate the overhead), use the funccount tool, e.g.:</p>
<p># funccount c:open</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein</p> <h2>SEE ALSO</h2>
<p>funccount(8), funclatency(8), argdist(8), <a href="/docs/linux/man/8-trace/">trace</a>(8)</p>
