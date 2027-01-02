---
title: "funclatency-bpfcc(8)"
name: "funclatency-bpfcc"
section: "8"
letter: "f"
url: "/docs/linux/man/8-funclatency-bpfcc/"
description: "funclatency – Time functions and print latency as a histogram."
---

<p>funclatency – Time functions and print latency as a histogram.</p> <h2>SYNOPSIS</h2>
<pre><code>funclatency [-h] [-p PID] [-i INTERVAL] [-d DURATION] [-T] [-u] [-m] [-F] [-r] [-v] pattern</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces function calls and times their duration (latency), and shows the latency distribution as a histogram. The time is measured from when the function is called to when it returns, and is inclusive of both on-CPU time and time spent blocked.</p>
<p>This tool uses in-kernel eBPF maps for storing timestamps and the histogram, for efficiency.</p>
<p>Currently nested or recursive functions are not supported properly, and timestamps will be overwritten, creating dubious output. Try to match single functions, or groups of functions that run at the same stack layer, and don't ultimately call each other.</p>
<p>WARNING: This uses dynamic tracing of (what can be many) functions, an activity that has had issues on some kernel versions (risk of panics or freezes). Test, and know what you are doing, before use.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<p>pattern Function name or search pattern. Supports &quot;*&quot; wildcards. See EXAMPLES. You can also use -r for regular expressions.</p>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only.</dd> 
<dt>-i INTERVAL</dt> 
<dd>Print output every interval seconds.</dd> 
<dt>-d DURATION</dt> 
<dd>Total duration of trace, in seconds.</dd> 
<dt>-l LEVEL</dt> 
<dd>Set the level of nested or recursive functions.</dd> 
<dt>-T</dt> 
<dd>Include timestamps on output.</dd> 
<dt>-u</dt> 
<dd>Output histogram in microseconds.</dd> 
<dt>-m</dt> 
<dd>Output histogram in milliseconds.</dd> 
<dt>-F</dt> 
<dd>Print a separate histogram per function matched.</dd> 
<dt>-r</dt> 
<dd>Use regular expressions for the search pattern.</dd> 
<dt>-v</dt> 
<dd>Print the BPF program (for debugging purposes).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Time the do_sys_open() kernel function, and print the distribution as a histogram:</dt> 
<dd># <b>funclatency do_sys_open</b></dd> 
<dt>Time the read() function in libc across all processes on the system:</dt> 
<dd># <b>funclatency c:read</b></dd> 
<dt>Time vfs_read(), and print the histogram in units of microseconds:</dt> 
<dd># <b>funclatency -u vfs_read</b></dd> 
<dt>Time do_nanosleep(), and print the histogram in units of milliseconds:</dt> 
<dd># <b>funclatency -m do_nanosleep</b></dd> 
<dt>Time libc open(), and print output every 2 seconds, for duration 10 seconds:</dt> 
<dd># <b>funclatency -i 2 -d 10 c:read</b></dd> 
<dt>Time vfs_read(), and print output every 5 seconds, with timestamps:</dt> 
<dd># <b>funclatency -mTi 5 vfs_read</b></dd> 
<dt>Time vfs_read() for process ID 181 only:</dt> 
<dd># <b>funclatency -p 181 vfs_read</b></dd> 
<dt>Time both vfs_fstat() and vfs_fstatat() calls, by use of a wildcard:</dt> 
<dd># <b>funclatency 'vfs_fstat*'</b></dd> 
<dt>Time both vfs_fstat* calls, and print a separate histogram for each:</dt> 
<dd># <b>funclatency -F 'vfs_fstat*'</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>necs</dt> 
<dd>Nanosecond range</dd> 
<dt>usecs</dt> 
<dd>Microsecond range</dd> 
<dt>msecs</dt> 
<dd>Millisecond range</dd> 
<dt>count</dt> 
<dd>How many calls fell into this range</dd> 
<dt>distribution</dt> 
<dd>An ASCII bar chart to visualize the distribution (count column)</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces kernel functions and maintains in-kernel timestamps and a histogram, which are asynchronously copied to user-space. While this method is very efficient, the rate of kernel functions can also be very high (&gt;1M/sec), at which point the overhead is expected to be measurable. Measure in a test environment and understand overheads before use. You can also use funccount to measure the rate of kernel functions over a short duration, to set some expectations before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg, Sasha Goldshtein</p> <h2>SEE ALSO</h2>
<p>funccount(8)</p>
