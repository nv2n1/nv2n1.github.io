---
title: "cachestat-perf(8)"
name: "cachestat-perf"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cachestat-perf/"
description: "cachestat – Measure page cache hits/misses. Uses Linux ftrace."
---

<p>cachestat – Measure page cache hits/misses. Uses Linux ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>cachestat [-Dht] [interval]</code></pre><h2>DESCRIPTION</h2>
<p>This tool provides basic cache hit/miss statistics for the Linux page cache.</p>
<p>Its current implementation uses Linux ftrace dynamic function profiling to create custom in-kernel counters, which is a workaround until such counters can be built-in to the kernel. Specifically, four kernel functions are counted:</p>
<dl> 
 
<dd>mark_page_accessed() for measuring cache accesses</dd> 
 
<dd>mark_buffer_dirty() for measuring cache writes</dd> 
 
<dd>add_to_page_cache_lru() for measuring page additions</dd> 
 
<dd>account_page_dirtied() for measuring page dirties</dd>
</dl>
<p>It is possible that these functions have been renamed (or are different logically) for your kernel version, and this script will not work as-is. This was written for a Linux 3.13 kernel, and tested on a few others versions. This script is a sandcastle: the kernel may wash some away, and you'll need to rebuild.</p>
<p>This program's implementation can be improved in the future when other kernel capabilities are made available. If you need a more reliable tool now, then consider other tracing alternatives (eg, SystemTap). This tool is really a proof of concept to see what ftrace can currently do.</p>
<p>WARNING: This uses dynamic tracing of kernel functions, and could cause kernel panics or freezes. Test, and know what you are doing, before use. It also traces cache activity, which can be frequent, and cost some overhead. The statistics should be treated as best-effort: there may be some error margin depending on unusual workload types.</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_FUNCTION_PROFILER, which you may already have enabled and available on recent kernels, and awk.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-D</dt> 
<dd>Include extra fields for debug purposes (see script).</dd> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-t</dt> 
<dd>Include timestamps in units of seconds.</dd> 
<dt>interval</dt> 
<dd>Output interval in seconds. Default is 1.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Show per-second page cache statistics:</dt> 
<dd># <b>cachestat</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time, in HH:MM:SS.</dd> 
<dt>HITS</dt> 
<dd>Number of page cache hits (reads). Each hit is for one memory page (the size depends on your processor architecture; commonly 4 Kbytes). Since this tool outputs at a timed interval, this field indicates the cache hit rate.</dd> 
<dt>MISSES</dt> 
<dd>Number of page cache misses (reads from storage I/O). Each miss is for one memory page. Cache misses should be causing disk I/O. Run <a href="/docs/linux/man/1-iostat/">iostat</a>(1) for correlation (although the miss count and size by the time disk I/O is issued can differ due to I/O subsystem merging).</dd> 
<dt>DIRTIES</dt> 
<dd>Number of times a page in the page cache was written to and thus &quot;dirtied&quot;. The same page may be counted multiple times per interval, if it is written to multiple times. This field gives an indication of how much cache churn there is, caused by applications writing data.</dd> 
<dt>RATIO</dt> 
<dd>The ratio of cache hits to total cache accesses (hits + misses), as a percentage.</dd> 
<dt>BUFFERS_MB</dt> 
<dd>Size of the buffer cache, for disk I/O. From /proc/meminfo.</dd> 
<dt>CACHED_MB</dt> 
<dd>Size of the page cache, for file system I/O. From /proc/meminfo.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This tool currently uses ftrace function profiling, which provides efficient in-kernel counters. However, the functions profiled are executed frequently, so the overheads can add up. Test and measure before use. My own testing showed around a 2% loss in application performance while this tool was running.</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection.</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-iostat/">iostat</a>(1), iosnoop(8)</p>
