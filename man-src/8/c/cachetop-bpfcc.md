---
title: "cachetop-bpfcc(8)"
name: "cachetop-bpfcc"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cachetop-bpfcc/"
description: "cachetop – Statistics for linux page cache hit/miss ratios per processes. Uses Linux eBPF/bcc."
---

<p>cachetop – Statistics for linux page cache hit/miss ratios per processes. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>cachetop [-p PID] [interval]</code></pre><h2>DESCRIPTION</h2>
<p>This traces four kernel functions and prints per-processes summaries every <b>interval</b> seconds. This can be useful for processes workload characterization, and looking for patterns in operation usage over time. It provides a <b>top</b>-like interface which by default sorts by <b>HITS</b> in ascending order.</p>
<p>This works by tracing kernel page cache functions using dynamic tracing, and will need updating to match any changes to these functions. Edit the script to customize which functions are traced.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-p PID</dt> 
<dd>Trace this PID only.</dd>
</dl> <h2>KEYBINDINGS</h2>
<p>The following keybindings can be used to control the output of <b>cachetop</b>.</p>
<dl> 
<dt><b>&lt;</b></dt> 
<dd>Use the previous column for sorting.</dd> 
<dt><b>&gt;</b></dt> 
<dd>Use the next column for sorting.</dd> 
<dt><b>r</b></dt> 
<dd>Toggle sorting order (default ascending).</dd> 
<dt><b>q</b></dt> 
<dd>Quit cachetop.</dd>
</dl> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Update summaries every five second:</dt> 
<dd># <b>cachetop</b></dd> 
<dt>Print summaries each second:</dt> 
<dd># <b>cachetop 1</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>PID</dt> 
<dd>Process ID of the process causing the cache activity.</dd> 
<dt>UID</dt> 
<dd>User ID of the process causing the cache activity.</dd> 
<dt>CMD</dt> 
<dd>Name of the process.</dd> 
<dt>HITS</dt> 
<dd>Number of page cache hits.</dd> 
<dt>MISSES</dt> 
<dd>Number of page cache misses.</dd> 
<dt>DIRTIES</dt> 
<dd>Number of dirty pages added to the page cache.</dd> 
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
<p>Emmanuel Bretelle, Rocky Xing</p> <h2>SEE ALSO</h2>
<p>cachestat (8)</p>
