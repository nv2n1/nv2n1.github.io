---
title: "funccount-bpfcc(8)"
name: "funccount-bpfcc"
section: "8"
letter: "f"
url: "/docs/linux/man/8-funccount-bpfcc/"
description: "funccount – Count function, tracepoint, and USDT probe calls matching a pattern. Uses Linux eBPF/bcc."
---

<p>funccount – Count function, tracepoint, and USDT probe calls matching a pattern. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>funccount [-h] [-p PID] [-i INTERVAL] [-d DURATION] [-T] [-r] [-c CPU] [-D] pattern</code></pre><h2>DESCRIPTION</h2>
<p>This tool is a quick way to determine which functions are being called, and at what rate. It uses in-kernel eBPF maps to count function calls.</p>
<p>WARNING: This uses dynamic tracing of (what can be many) functions, an activity that has had issues on some kernel versions (risk of panics or freezes). Test, and know what you are doing, before use.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<p>pattern Search pattern. Supports &quot;*&quot; wildcards. See EXAMPLES. You can also use -r for regular expressions.</p>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only.</dd> 
<dt>-i INTERVAL</dt> 
<dd>Print output every interval seconds.</dd> 
<dt>-d DURATION</dt> 
<dd>Total duration of trace in seconds.</dd> 
<dt>-T</dt> 
<dd>Include timestamps on output.</dd> 
<dt>-r</dt> 
<dd>Use regular expressions for the search pattern.</dd> 
<dt>-D</dt> 
<dd>Print the BPF program before starting (for debugging purposes).</dd> 
<dt>-c CPU</dt> 
<dd>Trace on this CPU only.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Count kernel functions beginning with &quot;vfs_&quot;, until Ctrl-C is hit:</dt> 
<dd># <b>funccount 'vfs_*'</b></dd> 
<dt>Count kernel functions beginning with &quot;tcp_send&quot;, until Ctrl-C is hit:</dt> 
<dd># <b>funccount 'tcp_send*'</b></dd> 
<dt>Print kernel functions beginning with &quot;vfs_&quot;, every second:</dt> 
<dd># <b>funccount -i 1 'vfs_*'</b></dd> 
<dt>Print kernel functions beginning with &quot;vfs_&quot;, for ten seconds only:</dt> 
<dd># <b>funccount -d 10 'vfs_*'</b></dd> 
<dt>Match kernel functions beginning with &quot;vfs_&quot;, using regular expressions:</dt> 
<dd># <b>funccount -r '^vfs_.*'</b></dd> 
<dt>Count vfs calls for process ID 181 only:</dt> 
<dd># <b>funccount -p 181 'vfs_*'</b></dd> 
<dt>Count calls to the sched_fork tracepoint, indicating a fork() performed:</dt> 
<dd># <b>funccount t:sched:sched_fork</b></dd> 
<dt>Count all GC USDT probes in the Node process:</dt> 
<dd># <b>funccount -p 185 u:node:gc*</b></dd> 
<dt>Count all malloc() calls in libc:</dt> 
<dd># <b>funccount c:malloc</b></dd> 
<dt>Count kernel functions beginning with &quot;vfs_&quot; on CPU 1 only:</dt> 
<dd># <b>funccount -c 1 'vfs_*'</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>FUNC</dt> 
<dd>Function name</dd> 
<dt>COUNT</dt> 
<dd>Number of calls while tracing</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces functions and maintains in-kernel counts, which are asynchronously copied to user-space. While the rate of calls be very high (&gt;1M/sec), this is a relatively efficient way to trace these events, and so the overhead is expected to be small for normal workloads. Measure in a test environment before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg, Sasha Goldshtein</p> <h2>SEE ALSO</h2>
<p>stackcount(8) funclatency(8) vfscount(8)</p>
