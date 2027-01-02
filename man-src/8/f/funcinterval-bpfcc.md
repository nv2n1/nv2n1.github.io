---
title: "funcinterval-bpfcc(8)"
name: "funcinterval-bpfcc"
section: "8"
letter: "f"
url: "/docs/linux/man/8-funcinterval-bpfcc/"
description: "funcinterval – Time interval between the same function, tracepoint as a histogram."
---

<p>funcinterval – Time interval between the same function, tracepoint as a histogram.</p> <h2>SYNOPSIS</h2>
<pre><code>funcinterval [-h] [-p PID] [-i INTERVAL] [-d DURATION] [-T] [-u] [-m] [-v] pattern</code></pre><h2>DESCRIPTION</h2>
<p>This tool times interval between the same function as a histogram.</p>
<p>eBPF/bcc is very suitable for platform performance tuning. By funclatency, we can profile specific functions to know how latency this function costs. However, sometimes performance drop is not about the latency of function but the interval between function calls. funcinterval is born for this purpose.</p>
<p>This tool uses in-kernel eBPF maps for storing timestamps and the histogram, for efficiency.</p>
<p>WARNING: This uses dynamic tracing of (what can be many) functions, an activity that has had issues on some kernel versions (risk of panics or freezes). Test, and know what you are doing, before use.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<p>pattern Function name. -h Print usage message.</p>
<dl> 
<dt>-p PID</dt> 
<dd>Trace this process ID only.</dd> 
<dt>-i INTERVAL</dt> 
<dd>Print output every interval seconds.</dd> 
<dt>-d DURATION</dt> 
<dd>Total duration of trace, in seconds.</dd> 
<dt>-T</dt> 
<dd>Include timestamps on output.</dd> 
<dt>-u</dt> 
<dd>Output histogram in microseconds.</dd> 
<dt>-m</dt> 
<dd>Output histogram in milliseconds.</dd> 
<dt>-v</dt> 
<dd>Print the BPF program (for debugging purposes).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Time the interval of do_sys_open() kernel function as a histogram:</dt> 
<dd># <b>funcinterval do_sys_open</b></dd> 
<dt>Time the interval of xhci_ring_ep_doorbell(), in microseconds:</dt> 
<dd># <b>funcinterval -u xhci_ring_ep_doorbell</b></dd> 
<dt>Time the interval of do_nanosleep(), in milliseconds</dt> 
<dd># <b>funcinterval -m do_nanosleep</b></dd> 
<dt>Output every 5 seconds, with timestamps:</dt> 
<dd># <b>funcinterval -mTi 5 vfs_read</b></dd> 
<dt>Time process 181 only:</dt> 
<dd># <b>funcinterval -p 181 vfs_read</b></dd> 
<dt>Time the interval of mm_vmscan_direct_reclaim_begin tracepoint:</dt> 
<dd># <b>funcinterval t:vmscan:mm_vmscan_direct_reclaim_begin</b></dd> 
<dt>Time the interval of c:malloc used by top every 3 seconds:</dt> 
<dd># <b>funcinterval -p `pidof -s top` -i 3 c:malloc</b></dd> 
<dt>Time /usr/local/bin/python main function:</dt> 
<dd># <b>funcinterval /usr/local/bin/python:main</b></dd>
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
<p>Edward Wu</p> <h2>SEE ALSO</h2>
<p>funclatency(8) funccount(8)</p>
