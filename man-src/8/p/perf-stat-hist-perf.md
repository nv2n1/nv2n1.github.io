---
title: "perf-stat-hist-perf(8)"
name: "perf-stat-hist-perf"
section: "8"
letter: "p"
url: "/docs/linux/man/8-perf-stat-hist-perf/"
description: "perf-stat-hist – histogram summary of tracepoint values. Uses Linux perf_events."
---

<p>perf-stat-hist – histogram summary of tracepoint values. Uses Linux perf_events.</p> <h2>SYNOPSIS</h2>
<pre><code>perf-stat-hist [-h] [-b buckets|-P power] [-m max] tracepoint variable [seconds]</code></pre><h2>DESCRIPTION</h2>
<p>This is a proof-of-concept showing in-kernel histograms using Linux perf_events (aka the &quot;perf&quot; command), on older kernels where perf_events does not have this native capability.</p>
<p>These histograms show the distribution of variable, allowing details including multiple modes and outliers to be studied.</p>
<p>This uses multiple counting tracepoints with different filters, one for each histogram bucket. While this is summarized in-kernel, the use of multiple tracepoints does add addiitonal overhead. Hopefully, in the future this this functionality will be provided in an efficient way from perf_events itself, at which point this tool can be deleted or rewritten.</p> <h2>REQUIREMENTS</h2>
<p>Linux perf_events: add linux-tools-common, run &quot;perf&quot;, then add any additional packages it requests. Also uses awk.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Usage message.</dd> 
<dt>-b buckets</dt> 
<dd>Specify a list of bucket points for the histogram as a string (eg, &quot;10 500 1000&quot;). The histogram will include buckets for less-than the minimum, and greater-than-or-equal-to the maximum. If a single value is specified, two statistics only are gathered: for less-than and for greater-than-or-equal-to. The overhead is relative to the number of buckets, so only specifying a single value costs the lowest overhead.</dd> 
<dt>-P power</dt> 
<dd>Power for power-of histogram. By default, a power-of-4 histogram is created. This and the -b option are exclusive.</dd> 
<dt>-m max</dt> 
<dd>Max value for power-of histograms.</dd> 
<dt>tracepoint</dt> 
<dd>Tracepoint specification. Eg, syscalls:sys_enter_read.</dd> 
<dt>variable</dt> 
<dd>The tracepoint variable name to summarize. To see what are available, cat the format file under /sys/kernel/debug/tracing/events/*/*/format.</dd> 
<dt>seconds</dt> 
<dd>Number of seconds to trace. If not specified, this runs until Ctrl-C.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace read() syscalls until Ctrl-C, and show histogram of requested size:</dt> 
<dd># <b>perf-stat-hist syscalls:sys_enter_read count</b></dd> 
<dt>Trace read() syscall completions until Ctrl-C, and show histogram of successful returned size:</dt> 
<dd># <b>perf-stat-hist syscalls:sys_exit_read ret</b></dd> 
<dt>Trace read() return sizes for 10 seconds, showing histogram:</dt> 
<dd># <b>perf-stat-hist syscalls:sys_exit_read ret 10</b></dd> 
<dt>Trace network transmits until Ctrl-C, and show histogram of packet size:</dt> 
<dd># <b>perf-stat-hist net:net_dev_xmit len</b></dd> 
<dt>Trace read() return sizes, using a power-of-10 histogram:</dt> 
<dd><b>perf-stat-hist -P 10 syscalls:sys_exit_read ret</b></dd> 
<dt>Trace read() return sizes, using a power-of-2 histogram, and a max of 1024:</dt> 
<dd><b>perf-stat-hist -P 2 -m 1024 syscalls:sys_exit_read ret</b></dd> 
<dt>Trace read() return sizes, using the specified bucket points:</dt> 
<dd><b>perf-stat-hist -b &quot;10 50 100 5000&quot; syscalls:sys_exit_read ret</b></dd> 
<dt>Trace read() return sizes, and bifurcate statistics by the value 10:</dt> 
<dd><b>perf-stat-hist -b 10 syscalls:sys_exit_read ret</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>Range</dt> 
<dd>Range of the histogram bucket, in units of the variable specified.</dd> 
<dt>Count</dt> 
<dd>Number of occurrences (tracepoint events) of the variable in this range.</dd> 
<dt>Distribution</dt> 
<dd>ASCII histogram representation of the Count column.</dd>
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
<p><a href="/docs/linux/man/1-perf/">perf</a>(1)</p>
