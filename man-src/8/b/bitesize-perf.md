---
title: "bitesize-perf(8)"
name: "bitesize-perf"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bitesize-perf/"
description: "bitesize – show disk I/O size as a histogram. Uses Linux perf_events."
---

<p>bitesize – show disk I/O size as a histogram. Uses Linux perf_events.</p> <h2>SYNOPSIS</h2>
<pre><code>bitesize [-h] [-b buckets] [seconds]</code></pre><h2>DESCRIPTION</h2>
<p>This can be used to characterize the distribution of block device (disk) I/O sizes. To study block device I/O in more detail, see iosnoop(8).</p>
<p>This uses multiple counting tracepoints with different filters, one for each histogram bucket. While this is summarized in-kernel, the use of multiple tracepoints does add addiitonal overhead, which is more evident if you add more buckets. In the future this functionality will be available in an efficient way in the kernel, and this tool can be rewritten.</p> <h2>REQUIREMENTS</h2>
<p>Linux perf_events: add linux-tools-common, run &quot;perf&quot;, then add any additional packages it requests. This also requires the block:block_rq_issue tracepoint, which should already be available in recent kernels.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Usage message.</dd> 
<dt>-b buckets</dt> 
<dd>Specify a list of bucket points for the histogram as a string (eg, &quot;10 500 1000&quot;). The histogram will include buckets for less-than the minimum, and greater-than-or-equal-to the maximum. If a single value is specified, two statistics only are gathered: for less-than and for greater-than-or-equal-to. The overhead is relative to the number of buckets, so only specifying a single value costs the lowest overhead.</dd> 
<dt>seconds</dt> 
<dd>Number of seconds to trace. If not specified, this runs until Ctrl-C.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace read() syscalls until Ctrl-C, and show histogram of requested size:</dt> 
<dd># <b>bitesize syscalls:sys_enter_read count</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>Kbytes</dt> 
<dd>Kbyte range of the histogram bucket.</dd> 
<dt>I/O</dt> 
<dd>Number of I/O that occurred in this range while tracing.</dd> 
<dt>Distribution</dt> 
<dd>ASCII histogram representation of the I/O column.</dd>
</dl> <h2>OVERHEAD</h2>
<p>While the counts are performed in-kernel, there is one tracepoint used per histogram bucket, so the overheads are higher than usual (relative to the number of buckets) than function counting using perf stat. The lowest overhead is when -b is used to specify one bucket only, bifurcating statistics.</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection.</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>iosnoop(8), iolatency(8), <a href="/docs/linux/man/1-iostat/">iostat</a>(1)</p>
