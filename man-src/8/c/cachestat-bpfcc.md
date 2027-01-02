---
title: "cachestat-bpfcc(8)"
name: "cachestat-bpfcc"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cachestat-bpfcc/"
description: "cachestat – Statistics for linux page cache hit/miss ratios. Uses Linux eBPF/bcc."
---

<p>cachestat – Statistics for linux page cache hit/miss ratios. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>cachestat [-T] [interval [count]]</code></pre><h2>DESCRIPTION</h2>
<p>This traces four kernel functions and prints per-second summaries. This can be useful for general workload characterization, and looking for patterns in operation usage over time.</p>
<p>This works by tracing kernel page cache functions using dynamic tracing, and will need updating to match any changes to these functions. Edit the script to customize which functions are traced.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Print summaries every second:</dt> 
<dd># <b>cachestat</b></dd> 
<dt>Print summaries every second with timestamp:</dt> 
<dd># <b>cachestat -T</b></dd> 
<dt>Print output every five seconds, three times:</dt> 
<dd># <b>cachestat 5 3</b></dd> 
<dt>Print output with timestamp every five seconds, three times:</dt> 
<dd># <b>cachestat -T 5 3</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Timestamp.</dd> 
<dt>HITS</dt> 
<dd>Number of page cache hits.</dd> 
<dt>MISSES</dt> 
<dd>Number of page cache misses.</dd> 
<dt>DIRTIES</dt> 
<dd>Number of dirty pages added to the page cache.</dd> 
<dt>HITRATIO</dt> 
<dd>The hit ratio as a percentage.</dd> 
<dt>READ_HIT%</dt> 
<dd>Read hit percent of page cache usage.</dd> 
<dt>WRITE_HIT%</dt> 
<dd>Write hit percent of page cache usage.</dd> 
<dt>BUFFERS_MB</dt> 
<dd>Buffers size taken from /proc/meminfo.</dd> 
<dt>CACHED_MB</dt> 
<dd>Cached amount of data in current page cache taken from /proc/meminfo.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces various kernel page cache functions and maintains in-kernel counts, which are asynchronously copied to user-space. While the rate of operations can be very high (&gt;1G/sec) we can have up to 34% overhead, this is still a relatively efficient way to trace these events, and so the overhead is expected to be small for normal workloads. Measure in a test environment.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Allan McAleavy</p> <h2>SEE ALSO</h2>
<p>https://github.com/brendangregg/perf-tools/blob/master/fs/cachestat</p>
